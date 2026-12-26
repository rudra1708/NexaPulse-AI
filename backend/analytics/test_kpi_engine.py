import json

from .schema_analyzer import analyze_database
from .kpi_engine import calculate_kpis
from ..services.dashboard_ai_service import generate_dashboard_plan


# ============================================================
# STEP 1
# GET DATABASE SCHEMA
# ============================================================

schema = analyze_database()


# ============================================================
# STEP 2
# GET AI DASHBOARD PLAN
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
# STEP 3
# CALCULATE REAL KPIs
# ============================================================

kpi_results = calculate_kpis(
    plan["kpis"]
)


# ============================================================
# DISPLAY RESULTS
# ============================================================

print("=" * 60)
print("NEXAPULSE AI - REAL KPI RESULTS")
print("=" * 60)

print(
    json.dumps(
        kpi_results,
        indent=4
    )
)