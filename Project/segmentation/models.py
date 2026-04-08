from django.db import models

class Prediction(models.Model):
    annual_income  = models.FloatField()
    spending_score = models.FloatField()
    cluster        = models.IntegerField()
    cluster_name   = models.CharField(max_length=100)
    created_at     = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.cluster_name} — {self.created_at:%Y-%m-%d %H:%M}"