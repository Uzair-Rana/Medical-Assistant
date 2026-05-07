from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Doctor, DoctorAvailability
from .serializers import DoctorSerializer, AvailabilitySerializer

# Create your views here.
@api_view(['GET'])
def doctor_list(request):
    specialization = request.GET.get('specialization')
    doctors = Doctor.objects.filter(specialization__icontains = specialization)
    serializer = DoctorSerializer(doctors, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def doctor_slot(request, doctor_id):
    slots = DoctorAvailability.objects.filter(doctor_id = doctor_id, is_booked =False)
    serializer = AvailabilitySerializer(slots, many=True)
    return Response(serializer.data)