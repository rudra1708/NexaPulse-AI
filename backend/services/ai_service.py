import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai.errors import ClientError


# ============================================================
# ENVIRONMENT
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]
ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE)


# ============================================================
# GEMINI CONFIGURATION
# ============================================================

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.7-flash"
)


if not API_KEY:
    raise RuntimeError(
        f"GEMINI_API_KEY not found.\n"
        f"Expected .env file at:\n{ENV_FILE}"
    )


client = genai.Client(
    api_key=API_KEY
)


# ============================================================
# LOCAL FALLBACK RECOMMENDATION
# ============================================================

def generate_local_recommendation(business_data):
    """
    Generates a deterministic recommendation locally.

    This function is used when Gemini is unavailable,
    especially when the Gemini free-tier quota is exhausted.
    """

    total_customers = business_data.get(
        "total_customers",
        0
    )

    churned_customers = business_data.get(
        "churned_customers",
        0
    )

    churn_rate = business_data.get(
        "churn_rate",
        0
    )

    average_tenure = business_data.get(
        "average_tenure",
        0
    )

    senior_citizens = business_data.get(
        "senior_citizens",
        0
    )

    senior_percentage = business_data.get(
        "senior_citizen_percentage",
        0
    )


    # --------------------------------------------------------
    # RISK LEVEL
    # --------------------------------------------------------

    if churn_rate >= 30:
        risk_level = "Critical"
        priority = "Immediate"

    elif churn_rate >= 20:
        risk_level = "High"
        priority = "High"

    elif churn_rate >= 10:
        risk_level = "Medium"
        priority = "Medium"

    else:
        risk_level = "Low"
        priority = "Low"


    # --------------------------------------------------------
    # KEY FINDING
    # --------------------------------------------------------

    key_finding = (
        f"The current customer churn rate is "
        f"{churn_rate:.2f}%, with "
        f"{churned_customers:,} churned customers "
        f"out of {total_customers:,}."
    )


    # --------------------------------------------------------
    # WHY IT MATTERS
    # --------------------------------------------------------

    why_it_matters = (
        "A high churn rate can reduce recurring revenue, "
        "increase customer acquisition costs, and indicate "
        "problems with customer satisfaction or service quality."
    )


    # --------------------------------------------------------
    # RECOMMENDATIONS
    # --------------------------------------------------------

    recommendations = [
        "Identify customers with high churn probability.",
        "Create targeted customer retention campaigns.",
        "Analyze common reasons behind customer churn.",
        "Offer personalized plans or retention incentives.",
        "Monitor churn rate regularly through the executive dashboard."
    ]


    # --------------------------------------------------------
    # EXPECTED IMPACT
    # --------------------------------------------------------

    expected_impact = (
        "Reducing churn can improve customer retention, "
        "protect recurring revenue, and reduce customer "
        "acquisition pressure."
    )


    # --------------------------------------------------------
    # RETURN STRUCTURED RESULT
    # --------------------------------------------------------

    return {
        "status": "fallback",
        "source": "local_business_rules",

        "risk_level": risk_level,

        "key_finding": key_finding,

        "why_it_matters": why_it_matters,

        "recommendations": recommendations,

        "priority": priority,

        "expected_impact": expected_impact,

        "monitor_kpi": "Churn Rate",

        "metrics": {
            "total_customers": total_customers,
            "churned_customers": churned_customers,
            "churn_rate": churn_rate,
            "average_tenure": average_tenure,
            "senior_citizens": senior_citizens,
            "senior_citizen_percentage": senior_percentage
        }
    }


# ============================================================
# GEMINI BUSINESS INSIGHT
# ============================================================

def generate_business_insight(data):
    """
    Generate an AI-powered business insight using Gemini.

    Expected input:

    {
        "question": "...",
        "business_data": {...}
    }
    """

    question = str(
        data.get("question", "")
    ).strip()

    business_data = data.get(
        "business_data",
        {}
    )


    if not question:
        return {
            "status": "error",
            "source": "validation",
            "message": "Please provide a business question."
        }


    # ========================================================
    # PROMPT
    # ========================================================

    prompt = f"""
You are NexaPulse AI, an intelligent Business
Intelligence and Customer Decision Assistant.

The user's question is the most important instruction.

USER QUESTION:
{question}

BUSINESS DATA:
{business_data}

Analyze the user's question using the provided business data.

IMPORTANT RULES:

1. Answer the exact question asked by the user.
2. Do not generate a generic report.
3. Use the provided business data where relevant.
4. Do not invent statistics.
5. If the question is about churn, focus on churn.
6. If the question is about customers, focus on customers.
7. If the question is about risks, focus on risks.
8. If the question asks for recommendations, provide actionable recommendations.
9. Keep the answer professional and concise.
10. Do not discuss unrelated KPIs.

Return the response using exactly this structure:

Risk Level:
[Low / Medium / High / Critical]

Key Finding:
[One concise finding]

Why It Matters:
[Business explanation]

Recommended Actions:
1. [Action]
2. [Action]
3. [Action]
4. [Action]

Priority:
[Immediate / High / Medium / Low]

Expected Impact:
[Expected business impact]

KPI to Monitor:
[Relevant KPI]

AI Confidence:
[High / Medium / Low]
"""


    # ========================================================
    # GEMINI REQUEST
    # ========================================================

    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )


        if not response or not response.text:

            raise RuntimeError(
                "Gemini returned an empty response."
            )


        return {
            "status": "success",
            "source": "gemini",
            "model": MODEL_NAME,
            "insight": response.text
        }


    # ========================================================
    # GEMINI QUOTA ERROR
    # ========================================================

    except ClientError as e:

        error_text = str(e)

        print("\n" + "=" * 70)
        print("GEMINI ERROR")
        print("=" * 70)
        print(error_text)
        print("=" * 70 + "\n")


        if (
            "429" in error_text
            or "RESOURCE_EXHAUSTED" in error_text
            or "quota" in error_text.lower()
        ):

            fallback = generate_local_recommendation(
                business_data
            )

            fallback["message"] = (
                "Gemini API quota is currently unavailable. "
                "NexaPulse AI switched to its local "
                "business recommendation engine."
            )

            return fallback


        raise RuntimeError(
            f"Gemini API error: {error_text}"
        )


    # ========================================================
    # OTHER ERRORS
    # ========================================================

    except Exception as e:

        print("\n" + "=" * 70)
        print("AI SERVICE ERROR")
        print("=" * 70)
        print(repr(e))
        print("=" * 70 + "\n")


        # Use local recommendation for service failures
        fallback = generate_local_recommendation(
            business_data
        )

        fallback["message"] = (
            "Gemini is temporarily unavailable. "
            "NexaPulse AI used the local recommendation engine."
        )

        return fallback