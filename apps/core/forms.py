from django import forms
from .models import Testimonial


class TestimonialForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput())

    class Meta:
        model = Testimonial
        fields = ("name", "role", "quote")
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "نام و نام خانوادگی"}),
            "role": forms.TextInput(attrs={"placeholder": "سمت یا نام شرکت (اختیاری)"}),
            "quote": forms.Textarea(attrs={"placeholder": "تجربه همکاری خود را بنویسید...", "rows": 6}),
        }

    def clean_website(self):
        value = self.cleaned_data["website"]
        if value:
            raise forms.ValidationError("درخواست نامعتبر است.")
        return value