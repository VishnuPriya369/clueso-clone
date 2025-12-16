
from django.urls import path
from .views import secure_view

urlpatterns = [
    path("secure/", secure_view),
]
