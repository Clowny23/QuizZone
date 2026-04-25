from django.db import models
from django.contrib.auth.models import User

class Score(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    topic = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES)
    score = models.IntegerField()
    total = models.IntegerField()
    time_data = models.JSONField(default=dict)
    date_played = models.DateTimeField(auto_now_add=True)

    def percentage(self):
        if self.total == 0:
            return 0
        return round((self.score / self.total) * 100, 1)

    def __str__(self):
        return f"{self.user.username} — {self.topic} — {self.score}/{self.total}"

    class Meta:
        ordering = ['-date_played']