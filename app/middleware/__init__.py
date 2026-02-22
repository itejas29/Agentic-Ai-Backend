"""
Enhanced error handling and response formatting middleware for SuperAgent API.
"""

from fastapi import Request, status
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Callable
import logging
import json

logger = logging.getLogger(__name__)


class ErrorHandlingMiddleware(BaseHTTPMiddleware):
    """
    Middleware to catch and format errors consistently across the API.
    """

    async def dispatch(self, request: Request, call_next: Callable) -> JSONResponse:
        try:
            response = await call_next(request)
            return response
        except Exception as exc:
            logger.error(
                f"API Error: {request.method} {request.url.path}",
                exc_info=exc,
            )

            # Default error response
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
            error_message = "Internal server error"
            error_detail = str(exc)

            # Determine error type and customize response
            if isinstance(exc, ValueError):
                status_code = status.HTTP_400_BAD_REQUEST
                error_message = "Invalid request"
            elif isinstance(exc, KeyError):
                status_code = status.HTTP_400_BAD_REQUEST
                error_message = "Missing required parameter"
            elif isinstance(exc, PermissionError):
                status_code = status.HTTP_403_FORBIDDEN
                error_message = "Access denied"
            elif isinstance(exc, FileNotFoundError):
                status_code = status.HTTP_404_NOT_FOUND
                error_message = "Resource not found"
            elif isinstance(exc, TimeoutError):
                status_code = status.HTTP_504_GATEWAY_TIMEOUT
                error_message = "Request timeout"

            return JSONResponse(
                status_code=status_code,
                content={
                    "success": False,
                    "error": {
                        "message": error_message,
                        "detail": error_detail,
                    },
                },
            )


def format_response(data: dict, success: bool = True) -> dict:
    """
    Format API response consistently.

    Args:
        data: Response data
        success: Whether the request was successful

    Returns:
        Formatted response dict
    """
    return {
        "success": success,
        "data": data if success else None,
        "error": None if success else data,
    }
