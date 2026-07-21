from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView
from .serializers import ReminderSerializer
from .permissions import IsOwner
from .tasks import send_email_reminder
from .models import Reminder
from rest_framework.permissions import AllowAny, IsAuthenticated

class ReminderView(ListCreateAPIView):
    # queryset=Reminder.objects.all()
    serializer_class=ReminderSerializer
    permission_classes=[IsAuthenticated, IsOwner]

    def get_queryset(self):
        return Reminder.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        reminder=serializer.save(owner=self.request.user)
        send_email_reminder.delay(reminder.id)


