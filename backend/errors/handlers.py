from fastapi import Request
from fastapi.responses import JSONResponse

from sqlalchemy.exc import SQLAlchemyError

from .exceptions import NexaPulseException


# ============================================================
# CUSTOM NEXAPULSE ERROR
# ============================================================

async def nexapulse_exception_handler(
    request: Request,
    exc: NexaPulseException
):

    return JSONResponse(

        status_code=exc.status_code,

        content={
            "status": "error",
            "message": exc.message,
            "error_code": exc.error_code
        }
    )


# ============================================================
# DATABASE ERROR
# ============================================================

async def database_exception_handler(
    request: Request,
    exc: SQLAlchemyError
):

    return JSONResponse(

        status_code=500,

        content={
            "status": "error",
            "message": "Database operation failed",
            "error_code": "DATABASE_ERROR"
        }
    )


# ============================================================
# VALIDATION ERROR
# ============================================================

async def validation_exception_handler(
    request: Request,
    exc
):

    return JSONResponse(

        status_code=422,

        content={
            "status": "error",
            "message": "Invalid request data",
            "error_code": "VALIDATION_ERROR",
            "details": exc.errors()
        }
    )


# ============================================================
# UNKNOWN ERROR
# ============================================================

async def general_exception_handler(
    request: Request,
    exc: Exception
):

    print(
        f"UNEXPECTED ERROR: {exc}"
    )

    return JSONResponse(

        status_code=500,

        content={
            "status": "error",
            "message": "An unexpected server error occurred",
            "error_code": "INTERNAL_SERVER_ERROR"
        }
    )