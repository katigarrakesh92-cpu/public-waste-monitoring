from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .forms import ComplaintForm
from .models import Complaint, StatusUpdate

def home(request):
    stats = {
        "total": Complaint.objects.count(),
        "resolved": Complaint.objects.filter(status="RESOLVED").count(),
        "pending": Complaint.objects.exclude(status__in=["RESOLVED", "REJECTED"]).count(),
    }
    recent = Complaint.objects.order_by("-created_at")[:4]
    return render(request, "complaints/home.html", {"stats": stats, "recent": recent})

def report_issue(request):
    if request.method == "POST":
        form = ComplaintForm(request.POST, request.FILES)
        if form.is_valid():
            complaint = form.save()
            StatusUpdate.objects.create(complaint=complaint, status=complaint.status, note="Complaint received.")
            return redirect("submitted", reference_id=complaint.reference_id)
    else:
        form = ComplaintForm()
    return render(request, "complaints/report.html", {"form": form})

def submitted(request, reference_id):
    complaint = get_object_or_404(Complaint, reference_id=reference_id)
    return render(request, "complaints/submitted.html", {"complaint": complaint})

def track(request):
    complaint = None
    searched = False
    reference_id = ""
    if request.method == "POST":
        reference_id = request.POST.get("reference_id", "").strip().upper()
        searched = True
        if reference_id:
            complaint = Complaint.objects.filter(reference_id=reference_id).first()
    return render(request, "complaints/track.html", {
        "complaint": complaint, "searched": searched, "reference_id": reference_id
    })

@staff_member_required
def dashboard(request):
    complaints = Complaint.objects.order_by("-created_at")
    status = request.GET.get("status", "")
    if status:
        complaints = complaints.filter(status=status)
    stats = {
        "total": Complaint.objects.count(),
        "submitted": Complaint.objects.filter(status="SUBMITTED").count(),
        "progress": Complaint.objects.filter(status__in=["ASSIGNED", "IN_PROGRESS"]).count(),
        "resolved": Complaint.objects.filter(status="RESOLVED").count(),
    }
    category_stats = Complaint.objects.values("category").annotate(total=Count("id")).order_by("-total")
    return render(request, "complaints/dashboard.html", {
        "complaints": complaints[:100], "stats": stats,
        "status_choices": Complaint.STATUS_CHOICES, "selected_status": status,
        "category_stats": category_stats,
    })

@staff_member_required
def update_complaint(request, reference_id):
    complaint = get_object_or_404(Complaint, reference_id=reference_id)
    if request.method == "POST":
        new_status = request.POST.get("status")
        valid_statuses = dict(Complaint.STATUS_CHOICES)
        note = request.POST.get("admin_note", "").strip()[:500]
        if new_status in valid_statuses:
            if new_status != complaint.status or note != complaint.admin_note:
                complaint.status = new_status
                complaint.admin_note = note
                complaint.save()
                StatusUpdate.objects.create(complaint=complaint, status=new_status, note=note)
                messages.success(request, "Complaint updated.")
            else:
                messages.info(request, "No changes were made.")
        else:
            messages.error(request, "Please select a valid status.")
    return redirect("dashboard")
