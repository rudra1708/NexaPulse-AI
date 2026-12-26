import copy
import json
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


def modify_dashboard_plan(
    current_plan,
    modification_command,
    schema
):
    """
    Modify an existing NexaPulse AI dashboard
    using the user's natural-language command.
    """

    command = (modification_command or "").strip()

    if not command:
        return current_plan

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is not configured."
        )

    client = genai.Client(
        api_key=api_key
    )

    prompt = f"""
You are the AI Dashboard Modifier for NexaPulse AI.

Modify the EXISTING dashboard according to the
user's exact command.

CURRENT DASHBOARD:
{json.dumps(current_plan, indent=2)}

USER COMMAND:
{command}

AVAILABLE DATABASE SCHEMA:
{json.dumps(schema, indent=2)}

STRICT RULES:

1. Follow the user's command exactly.

2. Preserve existing dashboard elements unless
   the user explicitly asks to remove or replace them.

3. Use ONLY tables and columns available in the schema.

4. NEVER invent database columns.

5. NEVER invent numerical values.

6. Python will calculate numerical values.

7. Supported charts:
   - bar
   - line
   - pie
   - scatter

8. Churn rate:
   - column = ChurnFlag
   - aggregation = average

9. Customer count:
   - aggregation = count

10. Numerical values such as MonthlyCharges
    and TotalCharges can use average or sum.

11. Scatter charts require numeric X and Y columns.

12. If the user says ADD:
    add the requested item.

13. If the user says REMOVE:
    remove only the requested item.

14. If the user says REPLACE:
    remove the requested item and add its replacement.

15. If the user says SHOW:
    add the requested analysis.

16. Return the COMPLETE UPDATED DASHBOARD PLAN.

17. Return ONLY valid JSON.

EXPECTED FORMAT:

{{
    "dashboard_title": "Dashboard title",

    "description": "Dashboard description",

    "kpis": [
        {{
            "name": "KPI name",
            "table": "real table name",
            "column": "real column name",
            "calculation": "count/sum/average/percentage/rate",
            "description": "KPI description"
        }}
    ],

    "charts": [
        {{
            "title": "Chart title",
            "type": "bar/line/pie/scatter",
            "table": "real table name",
            "x_column": "real column name",
            "y_column": "real column name",
            "aggregation": "count/sum/average",
            "description": "Chart description"
        }}
    ],

    "filters": [
        {{
            "name": "Filter name",
            "table": "real table name",
            "column": "real column name"
        }}
    ],

    "insights_to_generate": [
        "Insight question"
    ]
}}
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    text = response.text.strip()

    # Remove Markdown JSON fences if Gemini adds them
    if text.startswith("```json"):
        text = text[7:]

    if text.startswith("```"):
        text = text[3:]

    if text.endswith("```"):
        text = text[:-3]

    text = text.strip()

    try:
        updated_plan = json.loads(text)
    except json.JSONDecodeError:
        raise ValueError(
            "Gemini returned invalid JSON:\n\n"
            + text
        )

    return updated_plan