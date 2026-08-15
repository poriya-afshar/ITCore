from django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("testimonial/", views.testimonial_create, name="testimonial_create"),
    path("assistant/", views.assistant, name="assistant"),
    path("assistant/answer/", views.assistant_answer, name="assistant_answer"),
]