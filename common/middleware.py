import uuid
import time
import logging
from django.utils.deprecation import MiddlewareMixin

logger = logging.getLogger("healthmonolith")

class RequestLogMiddleware(MiddlewareMixin):
    def process_request(self, request):
        request.request_id = str(uuid.uuid4())
        request.start_time = time.monotonic()
        # log incoming
        logger.info("request_start", extra={
            "request_id": request.request_id,
            "method": request.method,
            "path": request.get_full_path(),
            "remote_addr": request.META.get("REMOTE_ADDR"),
        })

    def process_response(self, request, response):
        duration = None
        reqid = getattr(request, "request_id", None)
        if hasattr(request, "start_time"):
            duration = time.monotonic() - request.start_time
        logger.info("request_end", extra={
            "request_id": reqid,
            "method": request.method,
            "path": request.get_full_path(),
            "status_code": response.status_code,
            "duration_seconds": duration,
            "user_id": getattr(request.user, "id", None) if hasattr(request, "user") else None,
        })
        if hasattr(response, "charset"):
            response["X-Request-ID"] = reqid or ""
        return response
