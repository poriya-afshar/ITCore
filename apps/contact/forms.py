from django import forms
from .models import ContactMessage
from apps.services.models import Service


class ContactMessageForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput())

    class Meta:
        model = ContactMessage
        fields = ("name", "phone", "email", "service", "subject", "message")
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "نام و نام خانوادگی"}),
            "phone": forms.TextInput(attrs={"placeholder": "شماره تماس"}),
            "email": forms.EmailInput(attrs={"placeholder": "ایمیل (اختیاری)"}),
            "service": forms.Select(attrs={"placeholder": "نوع خدمت"}),
            "subject": forms.TextInput(attrs={"placeholder": "موضوع درخواست"}),
            "message": forms.Textarea(attrs={"placeholder": "چطور می‌توانیم کمک کنیم؟", "rows": 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["service"].queryset = Service.objects.filter(is_active=True)
        self.fields["service"].empty_label = "انتخاب نوع خدمت (اختیاری)"

    def clean_website(self):
        value = self.cleaned_data["website"]
        if value:
            raise forms.ValidationError("درخواست نامعتبر است.")
        return value