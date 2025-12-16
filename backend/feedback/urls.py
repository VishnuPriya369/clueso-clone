# from django.contrib import admin
# from django.urls import path, include
# from rest_framework_simplejwt.views import TokenObtainPairView

# urlpatterns = [
#     path("admin/", admin.site.urls),

#     # JWT Login
#     path("api/token/", TokenObtainPairView.as_view()),

#     # Users app
#     path("api/", include("users.urls")),
# ]



from django.urls import path
from .views import feedback_view, ai_summary_view

urlpatterns = [
    path("", feedback_view),
    path("summary/", ai_summary_view),
]
