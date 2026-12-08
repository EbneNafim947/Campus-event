from django import forms
from .models import AdjustmentRequest


class AdjustmentRequestForm(forms.ModelForm):
    class Meta:
        model = AdjustmentRequest
        fields = ["request_type", "details"]
        labels = {"request_type": "Support you need",
                  "details": "Anything else the organiser should know (optional)"}
        help_texts = {"details": "You do not need to share any medical information."}


class ResponseForm(forms.ModelForm):
    class Meta:
        model = AdjustmentRequest
        fields = ["status", "response"]
