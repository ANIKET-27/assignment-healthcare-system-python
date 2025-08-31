from rest_framework.response import Response
from rest_framework import status

def api_success(data=None, status_code=status.HTTP_200_OK):
    payload = {"data": data}
    return Response(payload, status=status_code)

def api_error(message, code="error", details=None, status_code=status.HTTP_400_BAD_REQUEST):
    payload = {"error": {"code": code, "message": message, "details": details or {}}}
    return Response(payload, status=status_code)
