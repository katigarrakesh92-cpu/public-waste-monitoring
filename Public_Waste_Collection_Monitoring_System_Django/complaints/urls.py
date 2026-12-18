from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("report/", views.report_issue, name="report"),
    path("submitted/<str:reference_id>/", views.submitted, name="submitted"),
    path("track/", views.track, name="track"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("dashboard/update/<str:reference_id>/", views.update_complaint, name="update_complaint"),
    path("staff-login/", auth_views.LoginView.as_view(template_name="complaints/login.html"), name="login"),
    path("staff-logout/", auth_views.LogoutView.as_view(next_page="home"), name="logout"),
]
