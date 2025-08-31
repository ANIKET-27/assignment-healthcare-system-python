from rest_framework import viewsets, permissions
from .models import Patient
from .serializers import PatientSerializer
from .services import PatientService
from rest_framework.response import Response
from rest_framework import status
from common.utils import api_error

class IsOwnerPermission(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return getattr(obj, "created_by", None) == request.user

class PatientViewSet(viewsets.ModelViewSet):
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return PatientService.list_patients_for_user(self.request.user)

    def perform_create(self, serializer):
        PatientService.create_patient(self.request.user, serializer.validated_data)
