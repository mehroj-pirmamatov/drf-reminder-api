from django.shortcuts import render
from .models import CustomUser
from .serializers import RegisterSerializers,LoginSerializers
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import generics
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.contrib.auth import authenticate

class RegisterView(generics.CreateAPIView):
    serializer_class=RegisterSerializers
    permission_classes=[AllowAny]

class LoginView(generics.GenericAPIView):
    # serializer_class=LoginSerializers
    permission_classes=[AllowAny]
    def post(self,request):
        serializer=LoginSerializers(data=request.data)
        if serializer.is_valid():
            username=serializer.validated_data['username']
            password=serializer.validated_data['password']
            user=authenticate(username=username,password=password)
            refresh=RefreshToken.for_user(user)
            return Response({
                'message':'success',
                'access':str(refresh.access_token),
                'refresh':str(refresh)
            })
        return Response(serializer.errors)
