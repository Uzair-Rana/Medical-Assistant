from django.db import models
from django.contrib.auth.models import User
from doctors.models import DoctorAvailability

# Create your models here.
class Appointment(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE)
    slot = models.OneToOneField(DoctorAvailability, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, default='booked')
    created_at = models.DateTimeField(auto_now_add=True)