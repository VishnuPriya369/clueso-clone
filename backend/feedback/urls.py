

from django.urls import path
from .views import feedback_view, ai_summary_view

urlpatterns = [
    path("", feedback_view),
    path("summary/", ai_summary_view),
]
