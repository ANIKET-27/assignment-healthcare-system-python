from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework import status
from .serializers import RegisterSerializer
from common.utils import api_success, api_error
from .services import UserService
import logging

logger = logging.getLogger("users")

class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            logger.info("registered_user", extra={"user_id": user.id, "email": user.email})
            return api_success({"id": user.id, "email": user.email}, status_code=status.HTTP_201_CREATED)
        return api_error("validation_error", details=serializer.errors, status_code=status.HTTP_400_BAD_REQUEST)
