from django.shortcuts import render
from rest_framework.generics import CreateAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from apps.user_auth.serializers import RegisterSerializer



class RegisterView(CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer


class PermissionedView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        return Response(
            {
                "message": "You are in protected view.",
                "user" : request.user.username,
            }
        )