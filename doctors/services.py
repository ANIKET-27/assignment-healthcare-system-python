from .models import Doctor
import logging

logger = logging.getLogger("doctors")

class DoctorService:
    @staticmethod
    def list_doctors(filters=None):
        qs = Doctor.objects.all().order_by("name")
        if filters:
            if "specialty" in filters:
                qs = qs.filter(specialty__icontains=filters["specialty"])
        return qs

    @staticmethod
    def create_doctor(data):
        doctor = Doctor.objects.create(**data)
        logger.info("doctor_created", extra={"doctor_id": doctor.id})
        return doctor
