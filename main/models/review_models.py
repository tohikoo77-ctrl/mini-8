from django.db import models

from main.models import User, New


class Review(models.Model):
    news = models.ForeignKey(New, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    comment = models.TextField()
    rating = models.IntegerField(default=0)  # 1–5 ball
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} -> {self.news}"