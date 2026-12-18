from django import forms
from .models import Complaint

class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ["category", "description", "location_text", "latitude", "longitude", "photo", "reporter_name"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4, "placeholder": "Describe the waste collection issue..."}),
            "location_text": forms.TextInput(attrs={"placeholder": "Street, area or nearby landmark"}),
            "latitude": forms.HiddenInput(),
            "longitude": forms.HiddenInput(),
            "reporter_name": forms.TextInput(attrs={"placeholder": "Optional"}),
        }

    def clean_photo(self):
        photo = self.cleaned_data.get("photo")
        if photo:
            if photo.size > 5 * 1024 * 1024:
                raise forms.ValidationError("Image must be 5 MB or smaller.")
            if photo.content_type not in ["image/jpeg", "image/png", "image/webp"]:
                raise forms.ValidationError("Upload a JPG, PNG or WEBP image.")
        return photo
