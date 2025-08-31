from rest_framework import viewsets, permissions
from .serializers import MappingSerializer
from .models import PatientDoctorMapping
from .services import MappingService
from doctors.models import Doctor
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from common.utils import api_error, api_success

class MappingViewSet(viewsets.ModelViewSet):
    serializer_class = MappingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return MappingService.list_mappings_for_user(self.request.user)

    def create(self, request, *args, **kwargs):
        patient_id = request.data.get("patient")
        doctor_id = request.data.get("doctor")
        try:
            doctor = Doctor.objects.get(id=doctor_id)
        except Doctor.DoesNotExist:
            return api_error("doctor_not_found", status_code=status.HTTP_404_NOT_FOUND)
        mapping, err = MappingService.assign_doctor_to_patient(request.user, patient_id, doctor)
        if err:
            return api_error(err, status_code=status.HTTP_403_FORBIDDEN)
        serializer = self.get_serializer(mapping)
        return Response({"data": serializer.data}, status=status.HTTP_201_CREATED)
