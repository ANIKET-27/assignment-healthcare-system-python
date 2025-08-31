from rest_framework import viewsets, permissions
from .models import Doctor
from .serializers import DoctorSerializer
from .services import DoctorService
from rest_framework.response import Response
from rest_framework import status

class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all().order_by("name")
    serializer_class = DoctorSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        q = DoctorService.list_doctors(self.request.query_params)
        return q
