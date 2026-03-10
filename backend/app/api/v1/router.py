from fastapi import APIRouter

from app.api.v1.endpoints import ai_review, auth, email, health, reports

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(reports.router, prefix="/reports", tags=["reports"])
api_router.include_router(ai_review.router, prefix="/ai-review", tags=["ai-review"])
api_router.include_router(email.router, prefix="/email", tags=["email"])
