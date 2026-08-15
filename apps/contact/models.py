from django.db import models
from apps.services.models import Service


class ContactMessage(models.Model):
	name = models.CharField(max_length=120, verbose_name="نام")
	phone = models.CharField(max_length=30, verbose_name="شماره تماس")
	email = models.EmailField(blank=True, verbose_name="ایمیل")
	service = models.ForeignKey(
		Service,
		on_delete=models.SET_NULL,
		blank=True,
		null=True,
		related_name="contact_messages",
		verbose_name="نوع خدمت",
	)
	subject = models.CharField(max_length=200, verbose_name="موضوع")
	message = models.TextField(verbose_name="پیام")
	is_read = models.BooleanField(default=False, verbose_name="خوانده شده")
	created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ارسال")

	class Meta:
		ordering = ["-created_at"]
		verbose_name = "پیام تماس"
		verbose_name_plural = "پیام‌های تماس"

	def __str__(self):
		return f"{self.name} - {self.subject}"
