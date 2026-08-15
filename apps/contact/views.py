from django.contrib import messages
from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from .forms import ContactMessageForm


def contact(request):
	form = ContactMessageForm(request.POST or None)
	if request.method == "POST" and form.is_valid():
		contact_message = form.save()
		notification_email = getattr(settings, "CONTACT_NOTIFICATION_EMAIL", "")
		if notification_email:
			send_mail(
				subject=f"درخواست جدید: {contact_message.subject}",
				message=contact_message.message,
				from_email=settings.DEFAULT_FROM_EMAIL,
				recipient_list=[notification_email],
				fail_silently=True,
			)
		messages.success(request, "پیام شما با موفقیت ارسال شد. به‌زودی با شما تماس می‌گیریم.")
		return redirect("contact")
	return render(request, "pages/contact.html", {"form": form})

# Create your views here.
