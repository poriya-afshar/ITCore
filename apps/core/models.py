from django.db import models


class Testimonial(models.Model):
	name = models.CharField(max_length=120, verbose_name="نام مشتری")
	role = models.CharField(max_length=160, blank=True, verbose_name="سمت یا شرکت")
	quote = models.TextField(verbose_name="متن نظر")
	is_active = models.BooleanField(default=True, verbose_name="فعال")
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["-created_at"]
		verbose_name = "نظر مشتری"
		verbose_name_plural = "نظرات مشتریان"

	def __str__(self):
		return self.name
