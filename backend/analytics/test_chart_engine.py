import json

from .schema_analyzer import analyze_database
from .chart_engine import generate_charts
from ..services.dashboard_ai_service import generate_dashboard_plan


# ============================================================
# STEP 1
# DATABASE SCHEMA
# ============================================================

schema = analyze_database()


# ============================================================
# STEP 2
# AI DASHBOARD PLAN
# ============================================================

business_type = "Telecom Customer Business"

business_goal = """
Reduce customer churn and improve customer retention.
Identify important customer segments and business KPIs.
"""


plan = generate_dashboard_plan(
    business_type,
    business_goal,
    schema
)


# ============================================================
# STEP 4
# GENERATE REAL CHART DATA
# ============================================================

chart_results = generate_charts(
    plan["charts"]
)


# ============================================================
# DISPLAY RESULTS
# ============================================================

print("=" * 60)
print("NEXAPULSE AI - CHART ENGINE RESULTS")
print("=" * 60)

print(
    json.dumps(
        chart_results,
        indent=4
    )
)