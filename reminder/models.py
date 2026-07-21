from django.db import models
from accounts.models import CustomUser

class Reminder(models.Model):
    title=models.CharField(max_length=50)
    desc=models.TextField()
    owner=models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
