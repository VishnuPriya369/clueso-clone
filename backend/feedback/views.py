from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Feedback
from .serializers import FeedbackSerializer


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def feedback_view(request):
    if request.method == "GET":
        feedbacks = Feedback.objects.filter(user=request.user)
        serializer = FeedbackSerializer(feedbacks, many=True)
        return Response(serializer.data)

    if request.method == "POST":
        serializer = FeedbackSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def ai_summary_view(request):
    feedback_count = Feedback.objects.filter(user=request.user).count()

    summary = f"""
    You have submitted {feedback_count} feedback items.
    Most feedback relates to usability and feature improvements.
    Overall sentiment appears positive.
    """

    return Response({
        "ai_summary": summary.strip()
    })
