from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    wins = models.IntegerField(default=0)
    losses = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.user.username}'s profile"

class GameResult(models.Model):
    player = models.ForeignKey(User, on_delete=models.CASCADE, related_name='games')
    opponent_name = models.CharField(max_length=150, blank=True)  # if you later add multiplayer
    result = models.CharField(max_length=10, choices=[('win', 'Win'), ('loss', 'Loss'), ('draw', 'Draw')])
    created_at = models.DateTimeField(auto_now_add=True)
    moves = models.JSONField(default=list, blank=True)  # list of moves, if you want to store

    def __str__(self):
        return f"{self.player.username} - {self.result} - {self.created_at}"