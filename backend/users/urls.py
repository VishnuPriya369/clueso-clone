# from django.urls import path
# from .views import SignupView, LoginView
# from .views import secure_view
# urlpatterns = [
#     path('signup/', SignupView.as_view()),
#     path('login/', LoginView.as_view()),
#     path("secure/", secure_view),

# ]


from django.urls import path
from .views import secure_view

urlpatterns = [
    path("secure/", secure_view),
]
