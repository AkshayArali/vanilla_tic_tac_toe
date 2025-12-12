from django.contrib.auth import authenticate, login, logout
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .serializers import RegisterSerializer, ProfileSerializer, GameResultSerializer
from .models import Profile, GameResult

class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({"message": "User created"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return Response({"message": "Logged in"})
        return Response({"error": "Invalid credentials"}, status=status.HTTP_400_BAD_REQUEST)


class LogoutView(APIView):
    def post(self, request):
        logout(request)
        return Response({"message": "Logged out"})


class ProfileView(APIView):
    def get(self, request):
        profile = request.user.profile
        serializer = ProfileSerializer(profile)
        return Response(serializer.data)


class GameResultView(APIView):
    def post(self, request):
        result = request.data.get('result')  # 'win' | 'loss' | 'draw'
        moves = request.data.get('moves', [])
        opponent_name = request.data.get('opponent_name', '')

        game_result = GameResult.objects.create(
            player=request.user,
            result=result,
            moves=moves,
            opponent_name=opponent_name
        )

        # update profile stats
        profile = request.user.profile
        if result == 'win':
            profile.wins += 1
        elif result == 'loss':
            profile.losses += 1
        profile.save()

        serializer = GameResultSerializer(game_result)
        return Response(serializer.data, status=status.HTTP_201_CREATED)