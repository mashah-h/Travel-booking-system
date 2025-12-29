from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from  django.contrib.auth import authenticate, login, logout
from .serializers import UserSerializer, LoginSerializer
from rest_framework.decorators import api_view, permission_classes


@api_view(['POST'])
@permission_classes([AllowAny])

def admin_login(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            user_serializer = UserSerializer(user)
            return Response(user_serializer.data, status=status.HTTP_200_OK)
        return Response({'error': 'Invalid credentials or not an admin user.'}, status=status.HTTP_401_UNAUTHORIZED)
    return Response(serializer.errors, status=status.HTTP_403_FORBIDDEN)


@api_view(['POST'])
def admin_logout(request):
    logout(request)
    return Response({'message': 'Logged out successfully.'}, status=status.HTTP_200_OK)


@api_view(['GET'])
def check_auth(request):
    if request.user.is_authenticated and request.user.is_staff:
        user_serializer = UserSerializer(request.user)
        return Response({'is_authenticated': True, 'user': user_serializer.data}, status=status.HTTP_200_OK)
    return Response({'is_authenticated': False}, status=status.HTTP_401_UNAUTHORIZED)



