import os
from pathlib import Path

from dotenv import load_dotenv

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from starlette.requests import Request
from starlette.middleware.sessions import SessionMiddleware

from sqlalchemy.exc import SQLAlchemyError

from .database import engine, Base
from . import models

from .routers import customers
from .routers import analytics
from .routers import kpi
from .routers import monitoring

try:
    from .routers import ml
except ImportError:
    ml = None

try:
    from .routers import ai
except ImportError:
    ai = None


# ============================================================
# ENVIRONMENT CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")

GOOGLE_REDIRECT_URI = os.getenv("GOOGLE_REDIRECT_URI")

SESSION_SECRET = os.getenv("SESSION_SECRET")


# ============================================================
# FASTAPI APPLICATION
# ============================================================

app = FastAPI(
    title="NexaPulse AI API",
    description=(
        "Business Intelligence and Customer "
        "Decision Platform"
    ),
    version="1.0.0"
)


# ============================================================
# SESSION MIDDLEWARE
# ============================================================

if not SESSION_SECRET:
    raise RuntimeError("SESSION_SECRET is missing from .env")

app.add_middleware(
    SessionMiddleware,
    secret_key=SESSION_SECRET,
    same_site="lax",
    https_only=False  # Local development only
)


# ============================================================
# DATABASE
# ============================================================

Base.metadata.create_all(bind=engine)


# ============================================================
# ROUTERS
# ============================================================

app.include_router(customers.router)
app.include_router(analytics.router)
app.include_router(kpi.router)
app.include_router(monitoring.router)

if ml is not None:
    app.include_router(ml.router)

if ai is not None:
    app.include_router(ai.router)


# ============================================================
# GOOGLE OAUTH CONFIGURATION
# ============================================================

if not GOOGLE_CLIENT_ID or not GOOGLE_CLIENT_SECRET:
    raise RuntimeError("Google OAuth credentials are missing")

from authlib.integrations.starlette_client import OAuth

oauth = OAuth()

oauth.register(
    name="google",
    client_id=GOOGLE_CLIENT_ID,
    client_secret=GOOGLE_CLIENT_SECRET,
    server_metadata_url=(
        "https://accounts.google.com/.well-known/openid-configuration"
    ),
    client_kwargs={
        "scope": "openid email profile"
    }
)


# ============================================================
# GOOGLE LOGIN
# ============================================================

@app.get("/auth/google/login")
async def google_login(request: Request):

    return await oauth.google.authorize_redirect(
        request,
        GOOGLE_REDIRECT_URI
    )


# ============================================================
# GOOGLE CALLBACK
# ============================================================

@app.get("/auth/google/callback")
async def google_callback(request: Request):

    try:

        token = await oauth.google.authorize_access_token(request)

        user_info = token.get("userinfo")

        if not user_info:
            raise HTTPException(
                status_code=401,
                detail="Unable to retrieve Google user information"
            )

        request.session["user"] = {
            "google_id": user_info.get("sub"),
            "name": user_info.get("name"),
            "email": user_info.get("email"),
            "picture": user_info.get("picture")
        }

        return {
            "status": "success",
            "message": "Google authentication successful",
            "user": request.session["user"]
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Google authentication failed"
        )


# ============================================================
# CURRENT USER
# ============================================================

@app.get("/auth/me")
async def get_current_user(request: Request):

    user = request.session.get("user")

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not authenticated"
        )

    return user


# ============================================================
# LOGOUT
# ============================================================

@app.get("/auth/logout")
async def logout(request: Request):

    request.session.clear()

    return {
        "status": "success",
        "message": "Logged out successfully"
    }


# ============================================================
# ROOT
# ============================================================

@app.get("/")
def root():

    return {
        "message": "NexaPulse AI Backend is running",
        "status": "success",
        "version": "1.0.0"
    }


# ============================================================
# HEALTH
# ============================================================

@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


# ============================================================
# DATABASE EXCEPTION HANDLER
# ============================================================

@app.exception_handler(SQLAlchemyError)
async def database_exception_handler(request, exc):

    return JSONResponse(
        status_code=500,
        content={
            "status": "error",
            "message": "A database error occurred"
        }
    )