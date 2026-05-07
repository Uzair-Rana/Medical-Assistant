from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction, IntegrityError
from django.contrib.auth import get_user_model
from doctors.models import DoctorAvailability
from .models import Appointment

# Create your views here.
@api_view(['POST'])
def book_appointment(request):
    slot_id = request.data.get("slot_id")
    user = request.user

    if not slot_id:
        return Response(
            {"error": "slot_id is required"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    if not user or not user.is_authenticated:
        User = get_user_model()
        user, _ = User.objects.get_or_create(
            username="guest_patient",
            defaults={"email": "guest@example.com"},
        )

    try:
        with transaction.atomic():
            slot = DoctorAvailability.objects.select_for_update().get(id=slot_id)

            if slot.is_booked or Appointment.objects.filter(slot=slot).exists():
                if not slot.is_booked:
                    slot.is_booked = True
                    slot.save(update_fields=["is_booked"])
                return Response(
                    {"error": "Slot already booked"},
                    status=status.HTTP_409_CONFLICT,
                )

            slot.is_booked = True
            slot.save(update_fields=["is_booked"])
            Appointment.objects.create(patient=user, slot=slot)

        return Response(
            {"message": "Appointment booked successfully", "status": "booked"},
            status=status.HTTP_201_CREATED,
        )
    except DoctorAvailability.DoesNotExist:
        return Response(
            {"error": "Slot not found"},
            status=status.HTTP_404_NOT_FOUND,
        )
    except IntegrityError:
        return Response(
            {"error": "Slot already booked"},
            status=status.HTTP_409_CONFLICT,
        )