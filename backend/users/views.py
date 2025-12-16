# from rest_framework.views import APIView
# from rest_framework.response import Response
# from django.contrib.auth import authenticate, login
# from .serializers import UserSerializer

# class SignupView(APIView):
#     permission_classes = []

#     def post(self, request):
#         serializer = UserSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({"message": "User created"})
#         return Response(serializer.errors, status=400)

# class LoginView(APIView):
#     permission_classes = []

#     def post(self, request):
#         user = authenticate(
#             username=request.data.get("username"),
#             password=request.data.get("password")
#         )
#         if user:
#             login(request, user)
#             return Response({"message": "Login successful"})
#         return Response({"error": "Invalid credentials"}, status=400)
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def secure_view(request):
    return Response({
        "message": "Authenticated user",
        "username": request.user.username
    })
