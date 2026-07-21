from celery import shared_task
from django.core.mail import send_mail
from .models import Reminder

@shared_task(bind=True,retries=2)
def send_email_reminder(self,reminder_id):
    try:
        reminder=Reminder.objects.get(id=reminder_id)

        send_mail(
        subject="assalomu Aleykum \n\n",
        message=f"'{reminder.title}' mana shu eslatmangiz yasaldi siz uchun.",
        from_email='mehrojpirmamatov@gmail.com',
        recipient_list=[reminder.owner.email],
        fail_silently=False
        )
        
    except Reminder.DoesNotExist:
        return f"Reminder {reminder_id} not found."
    
    except Exception as exc:
        raise self.retry(exc=exc, countdown=60)


