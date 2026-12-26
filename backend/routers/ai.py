from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from ..services.ai_service import generate_business_insight


# ============================================================
# ROUTER
# ============================================================

router = APIRouter(
    prefix="/ai",
    tags=["Generative AI"]
)


# ============================================================
# REQUEST MODEL
# ============================================================

class AIRequest(BaseModel):
    question: str
    business_data: dict


# ============================================================
# AI INSIGHT ENDPOINT
# ============================================================

@router.post("/insight")
def generate_insight(request: AIRequest):

    try:

        data = {
            "question": request.question,
            "business_data": request.business_data
        }

        result = generate_business_insight(data)

        return result

    except RuntimeError as e:

        print("AI RUNTIME ERROR:", repr(e))

        error_message = str(e)

        if (
            "429" in error_message
            or "quota" in error_message.lower()
            or "RESOURCE_EXHAUSTED" in error_message
        ):

            raise HTTPException(
                status_code=429,
                detail=(
                    "Gemini API quota exceeded. "
                    "Please try again later."
                )
            )

        raise HTTPException(
            status_code=500,
            detail=error_message
        )

    except Exception as e:

        print("AI ERROR:", repr(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )