from django.contrib import admin
from doctors.models import Doctor, DoctorAvailability
from diseases.models import Diseases, DiseaseSymptoms, Symptoms
from appointments.models import Appointment

# Register models
admin.site.register(Symptoms)
admin.site.register(Diseases)
admin.site.register(DiseaseSymptoms)
admin.site.register(Doctor)
admin.site.register(DoctorAvailability)
admin.site.register(Appointment)