from .models import User
from django.db import IntegrityError
from django.core.exceptions import ObjectDoesNotExist
import logging

logger = logging.getLogger("users")

class UserService:
    @staticmethod
    def create_user(email, password, full_name=None):
        try:
            user = User.objects.create_user(email=email, password=password, full_name=full_name or "")
            logger.info("user_created", extra={"email": email, "user_id": user.id})
            return user
        except IntegrityError as e:
            logger.warning("create_user_failed", extra={"email": email, "error": str(e)})
            raise

    @staticmethod
    def get_user_by_id(user_id):
        try:
            return User.objects.get(id=user_id)
        except ObjectDoesNotExist:
            return None
