from .models import Patient
import logging
from django.core.exceptions import ObjectDoesNotExist

logger = logging.getLogger("patients")

class PatientService:
    @staticmethod
    def create_patient(user, data):
        patient = Patient.objects.create(created_by=user, **data)
        logger.info("patient_created", extra={"patient_id": patient.id, "created_by": user.id})
        return patient

    @staticmethod
    def get_patient_for_user(user, patient_id):
        try:
            return Patient.objects.get(id=patient_id, created_by=user)
        except ObjectDoesNotExist:
            return None

    @staticmethod
    def list_patients_for_user(user):
        return Patient.objects.filter(created_by=user).order_by("-created_at")
