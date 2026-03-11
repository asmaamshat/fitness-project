from django.db import models
from django.contrib.auth.models import User

class Workout(models.Model):
    SPORT_CHOICES = [
        ("Running", "Running"),
        ("Walking", "Walking"),
        ("Swimming", "Swimming"),
        ("Cycling", "Cycling"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    sport = models.CharField(max_length=20, choices=SPORT_CHOICES)
    date = models.DateField()
    duration = models.PositiveIntegerField(help_text="Duration in minutes")
    distance = models.DecimalField(max_digits=6, decimal_places=2, help_text="Distance in km")
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.sport} - {self.date}"