
from django.urls import path
from .views import *

urlpatterns = [
    path('reminder/',ReminderView.as_view())
]
