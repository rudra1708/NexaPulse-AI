import json

from .schema_analyzer import analyze_database
from ..services.dashboard_ai_service import generate_dashboard_plan


# ============================================================
# GET ACTUAL DATABASE SCHEMA
# ============================================================

schema = analyze_database()


# ============================================================
# BUSINESS INFORMATION
# ============================================================

business_type = "Telecom Customer Business"

business_goal = """
Reduce customer churn and improve customer retention.
Identify important customer segments and business KPIs.
"""


# ============================================================
# ASK GEMINI TO DESIGN DASHBOARD
# ============================================================

plan = generate_dashboard_plan(
    business_type,
    business_goal,
    schema
)


# ============================================================
# DISPLAY RESULT
# ============================================================

print("=" * 60)
print("NEXAPULSE AI - AI DASHBOARD PLAN")
print("=" * 60)

print(
    json.dumps(
        plan,
        indent=4
    )
)