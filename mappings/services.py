from .models import PatientDoctorMapping
from patients.services import PatientService
from django.core.exceptions import ObjectDoesNotExist
import logging

logger = logging.getLogger("mappings")

class MappingService:
    @staticmethod
    def assign_doctor_to_patient(user, patient_id, doctor):
        # Ensure patient belongs to user
        patient = PatientService.get_patient_for_user(user, patient_id)
        if not patient:
            return None, "patient_not_found_or_not_owned"
        mapping, created = PatientDoctorMapping.objects.get_or_create(patient=patient, doctor=doctor)
        logger.info("mapping_assigned", extra={"patient_id": patient.id, "doctor_id": doctor.id, "created": created})
        return mapping, None

    @staticmethod
    def list_mappings_for_user(user):
        return PatientDoctorMapping.objects.filter(patient__created_by=user).select_related("patient","doctor")
