import copy
import json
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# ============================================================
# PROJECT / ENVIRONMENT
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]

ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE)


# ============================================================
# GEMINI CONFIGURATION
# ============================================================

MODEL_NAME = "gemini-3.6-flash"

SUPPORTED_CHARTS = {
    "bar",
    "line",
    "pie",
    "scatter"
}


# ============================================================
# GEMINI CLIENT
# ============================================================

def get_gemini_client():

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:

        raise ValueError(
            f"GEMINI_API_KEY not found.\n"
            f"Expected .env file at:\n{ENV_FILE}"
        )

    return genai.Client(
        api_key=api_key
    )


# ============================================================
# CLEAN GEMINI JSON
# ============================================================

def clean_json_response(text):

    if not text:

        raise ValueError(
            "Gemini returned an empty response."
        )

    text = text.strip()

    if text.startswith("```"):

        text = re.sub(
            r"^```(?:json)?\s*",
            "",
            text,
            flags=re.I
        )

        text = re.sub(
            r"\s*```$",
            "",
            text
        )

    return text.strip()


# ============================================================
# SCHEMA HELPERS
# ============================================================

def _schema_tables(schema):

    if not isinstance(schema, dict):

        return {}

    # Format:
    # {
    #     "tables": {
    #         "customers": [...]
    #     }
    # }

    if isinstance(
        schema.get("tables"),
        dict
    ):

        return schema["tables"]


    # Format:
    # {
    #     "tables": [
    #         {
    #             "name": "customers",
    #             "columns": [...]
    #         }
    #     ]
    # }

    if isinstance(
        schema.get("tables"),
        list
    ):

        result = {}

        for item in schema["tables"]:

            if (
                isinstance(item, dict)
                and item.get("name")
            ):

                result[item["name"]] = (
                    item.get(
                        "columns",
                        []
                    )
                )

        return result


    # Fallback

    return {
        key: value
        for key, value in schema.items()
        if isinstance(
            value,
            (list, dict)
        )
        and key not in {
            "database",
            "row_counts"
        }
    }


# ============================================================
# COLUMNS FOR TABLE
# ============================================================

def _columns_for_table(value):

    if isinstance(value, dict):

        columns = value.get(
            "columns",
            value.get(
                "column_names",
                []
            )
        )

        if isinstance(
            columns,
            dict
        ):

            return list(
                columns.keys()
            )

        if isinstance(
            columns,
            list
        ):

            result = []

            for column in columns:

                if isinstance(
                    column,
                    str
                ):

                    result.append(
                        column
                    )

                elif (
                    isinstance(
                        column,
                        dict
                    )
                    and column.get("name")
                ):

                    result.append(
                        column["name"]
                    )

            return result


    if isinstance(
        value,
        list
    ):

        result = []

        for column in value:

            if isinstance(
                column,
                str
            ):

                result.append(
                    column
                )

            elif (
                isinstance(
                    column,
                    dict
                )
                and column.get("name")
            ):

                result.append(
                    column["name"]
                )

        return result


    return []


# ============================================================
# SCHEMA → TABLE/COLUMNS
# ============================================================

def schema_columns(schema):

    result = {}

    tables = _schema_tables(
        schema
    )

    for table, value in tables.items():

        result[table] = (
            _columns_for_table(
                value
            )
        )

    return result


# ============================================================
# FIND TABLE
# ============================================================

def _find_table(
    schema,
    preferred=None
):

    tables = schema_columns(
        schema
    )

    # Preferred table

    if preferred:

        for table in tables:

            if (
                table.lower()
                == preferred.lower()
            ):

                return table


    # Project table priority

    priority = [
        "powerbi_customer_analytics",
        "customer_analytics",
        "customers",
        "sales",
        "reviews"
    ]

    for name in priority:

        for table in tables:

            if (
                table.lower()
                == name.lower()
            ):

                return table


    if tables:

        return next(
            iter(tables)
        )


    return "customers"


# ============================================================
# FIND COLUMN
# ============================================================

def _find_column(
    schema,
    aliases,
    numeric=False
):

    aliases = [
        str(alias)
        .lower()
        .replace("_", " ")
        for alias in aliases
    ]

    tables = schema_columns(
        schema
    )

    priority = [
        "powerbi_customer_analytics",
        "customer_analytics",
        "customers",
        "sales",
        "reviews"
    ]

    ordered_tables = []

    for priority_table in priority:

        for table in tables:

            if (
                table.lower()
                == priority_table.lower()
                and table
                not in ordered_tables
            ):

                ordered_tables.append(
                    table
                )

    ordered_tables += [
        table
        for table in tables
        if table not in ordered_tables
    ]


    # Exact match

    for table in ordered_tables:

        for column in tables[table]:

            normalized = (
                column
                .lower()
                .replace("_", " ")
            )

            if normalized in aliases:

                return table, column


    # Partial match

    for table in ordered_tables:

        for column in tables[table]:

            normalized = (
                column
                .lower()
                .replace("_", " ")
            )

            for alias in aliases:

                if (
                    alias in normalized
                    or normalized in alias
                ):

                    return table, column


    return None, None


# ============================================================
# WORD MATCH
# ============================================================

def _has_word(
    command,
    *words
):

    text = command.lower()

    return any(
        re.search(
            rf"\b{re.escape(word)}\b",
            text
        )
        for word in words
    )


# ============================================================
# COMMAND → INTENTS
# ============================================================

def _command_intents(
    command,
    schema
):

    command = (
        command
        or ""
    ).lower()

    intents = []


    # ========================================================
    # CHURN
    # ========================================================

    churn_requested = _has_word(
        command,
        "churn",
        "churned",
        "retention"
    )


    dimensions = [

        (
            "contract",
            [
                "contract",
                "contract type",
                "contract commitment"
            ],
            ["Contract"]
        ),

        (
            "payment",
            [
                "payment",
                "payment method",
                "payments"
            ],
            ["PaymentMethod"]
        ),

        (
            "internet",
            [
                "internet",
                "internet service",
                "service type"
            ],
            ["InternetService"]
        ),

        (
            "tech",
            [
                "tech support",
                "support"
            ],
            ["TechSupport"]
        ),

        (
            "senior",
            [
                "senior citizen",
                "senior customers"
            ],
            ["SeniorCitizen"]
        ),

        (
            "partner",
            [
                "partner"
            ],
            ["Partner"]
        ),

        (
            "dependents",
            [
                "dependents",
                "dependent"
            ],
            ["Dependents"]
        ),

        (
            "gender",
            [
                "gender"
            ],
            ["gender"]
        ),

        (
            "paperless",
            [
                "paperless"
            ],
            ["PaperlessBilling"]
        )
    ]


    if churn_requested:

        found = False

        for (
            _,
            phrases,
            aliases
        ) in dimensions:

            if any(
                phrase in command
                for phrase in phrases
            ):

                table, column = (
                    _find_column(
                        schema,
                        aliases
                    )
                )

                if column:

                    intents.append({

                        "kind":
                            "churn_by",

                        "table":
                            table,

                        "dimension":
                            column,

                        "title":
                            f"Churn Rate by {column}"
                    })

                    found = True


        # Overall churn

        if not found:

            table, column = (
                _find_column(
                    schema,
                    ["ChurnFlag"]
                )
            )

            if column:

                intents.append({

                    "kind":
                        "churn_overall",

                    "table":
                        table,

                    "dimension":
                        None,

                    "title":
                        "Customer Churn Rate"
                })


    # ========================================================
    # SCATTER
    # ========================================================

    scatter_pairs = [

        (
            (
                "tenure",
                "account tenure",
                "months"
            ),

            (
                "monthly charges",
                "monthly charge",
                "charges"
            )
        ),

        (
            (
                "monthly charges",
                "monthly charge"
            ),

            (
                "tenure",
                "account tenure"
            )
        ),

        (
            (
                "total charges",
                "total charge"
            ),

            (
                "tenure",
                "account tenure"
            )
        )
    ]


    if _has_word(
        command,
        "scatter",
        "versus",
        "vs",
        "relationship",
        "correlation"
    ):

        for (
            left_aliases,
            right_aliases
        ) in scatter_pairs:

            if (
                any(
                    alias in command
                    for alias
                    in left_aliases
                )
                and
                any(
                    alias in command
                    for alias
                    in right_aliases
                )
            ):

                table_x, x = (
                    _find_column(
                        schema,
                        left_aliases
                    )
                )

                table_y, y = (
                    _find_column(
                        schema,
                        right_aliases
                    )
                )

                if (
                    x
                    and y
                    and table_x == table_y
                ):

                    intents.append({

                        "kind":
                            "scatter",

                        "table":
                            table_x,

                        "x":
                            x,

                        "y":
                            y,

                        "title":
                            f"{x} vs {y}"
                    })

                    break


    # ========================================================
    # CUSTOMER DISTRIBUTION
    # ========================================================

    distribution_map = [

        (
            [
                "customers by gender",
                "customer gender",
                "gender distribution"
            ],
            ["gender"]
        ),

        (
            [
                "customers by internet",
                "internet service distribution",
                "internet service"
            ],
            ["InternetService"]
        ),

        (
            [
                "customers by contract",
                "contract distribution"
            ],
            ["Contract"]
        ),

        (
            [
                "customers by payment",
                "payment distribution"
            ],
            ["PaymentMethod"]
        )
    ]


    if not churn_requested:

        for (
            phrases,
            aliases
        ) in distribution_map:

            if any(
                phrase in command
                for phrase in phrases
            ):

                table, column = (
                    _find_column(
                        schema,
                        aliases
                    )
                )

                if column:

                    intents.append({

                        "kind":
                            "count_by",

                        "table":
                            table,

                        "dimension":
                            column,

                        "title":
                            f"Customers by {column}"
                    })


    # ========================================================
    # MONTHLY CHARGES
    # ========================================================

    if _has_word(
        command,
        "monthly charges",
        "monthly charge"
    ):

        table, column = (
            _find_column(
                schema,
                ["MonthlyCharges"]
            )
        )

        if (
            column
            and _has_word(
                command,
                "average",
                "mean",
                "trend",
                "by"
            )
        ):

            intents.append({

                "kind":
                    "numeric",

                "table":
                    table,

                "column":
                    column,

                "title":
                    "Average Monthly Charges"
            })


    # ========================================================
    # TOTAL CHARGES
    # ========================================================

    if (
        _has_word(
            command,
            "total charges",
            "total charge"
        )
        and
        _has_word(
            command,
            "average",
            "mean",
            "trend"
        )
    ):

        table, column = (
            _find_column(
                schema,
                ["TotalCharges"]
            )
        )

        if column:

            intents.append({

                "kind":
                    "numeric",

                "table":
                    table,

                "column":
                    column,

                "title":
                    "Average Total Charges"
            })


    return intents


# ============================================================
# INTENT → CHART
# ============================================================

def _intent_to_chart(intent):

    kind = intent.get(
        "kind"
    )


    # CHURN BY DIMENSION

    if kind == "churn_by":

        return {

            "title":
                intent["title"],

            "type":
                "bar",

            "table":
                intent["table"],

            "x_column":
                intent["dimension"],

            "y_column":
                "ChurnFlag",

            "aggregation":
                "average",

            "description":
                (
                    "Churn rate grouped by "
                    f"{intent['dimension']}."
                )
        }


    # OVERALL CHURN

    if kind == "churn_overall":

        return {

            "title":
                intent["title"],

            "type":
                "pie",

            "table":
                intent["table"],

            "x_column":
                "ChurnFlag",

            "y_column":
                None,

            "aggregation":
                "count",

            "description":
                (
                    "Customer churn versus "
                    "retained customer distribution."
                )
        }


    # COUNT BY

    if kind == "count_by":

        return {

            "title":
                intent["title"],

            "type":
                "bar",

            "table":
                intent["table"],

            "x_column":
                intent["dimension"],

            "y_column":
                None,

            "aggregation":
                "count",

            "description":
                (
                    "Customer count grouped by "
                    f"{intent['dimension']}."
                )
        }


    # SCATTER

    if kind == "scatter":

        return {

            "title":
                intent["title"],

            "type":
                "scatter",

            "table":
                intent["table"],

            "x_column":
                intent["x"],

            "y_column":
                intent["y"],

            "aggregation":
                "average",

            "description":
                (
                    "Relationship between "
                    f"{intent['x']} and "
                    f"{intent['y']}."
                )
        }


    # NUMERIC

    if kind == "numeric":

        return {

            "title":
                intent["title"],

            "type":
                "bar",

            "table":
                intent["table"],

            "x_column":
                intent["column"],

            "y_column":
                intent["column"],

            "aggregation":
                "average",

            "description":
                (
                    "Average value of "
                    f"{intent['column']}."
                )
        }


    return None


# ============================================================
# INTENT → KPI
# ============================================================

def _intent_to_kpi(intent):

    kind = intent.get(
        "kind"
    )


    if kind == "churn_overall":

        return {

            "name":
                "Overall Churn Rate",

            "table":
                intent["table"],

            "column":
                "ChurnFlag",

            "calculation":
                "average",

            "description":
                "Average ChurnFlag expressed as a percentage."
        }


    if kind == "churn_by":

        return {

            "name":
                "Churn Rate",

            "table":
                intent["table"],

            "column":
                "ChurnFlag",

            "calculation":
                "average",

            "description":
                "Average ChurnFlag expressed as a percentage."
        }


    if kind == "count_by":

        return {

            "name":
                "Total Customers",

            "table":
                intent["table"],

            "column":
                intent["dimension"],

            "calculation":
                "count",

            "description":
                "Number of customer records."
        }


    if kind == "numeric":

        return {

            "name":
                intent["title"],

            "table":
                intent["table"],

            "column":
                intent["column"],

            "calculation":
                "average",

            "description":
                (
                    "Average value of "
                    f"{intent['column']}."
                )
        }


    return None


# ============================================================
# VALIDATE DASHBOARD PLAN
# ============================================================

def validate_dashboard_plan(
    plan,
    schema=None
):

    if not isinstance(
        plan,
        dict
    ):

        raise ValueError(
            "Dashboard plan must be a JSON object."
        )


    plan.setdefault(
        "dashboard_title",
        "NexaPulse AI Dashboard"
    )

    plan.setdefault(
        "description",
        "AI-generated business intelligence dashboard."
    )

    plan.setdefault(
        "kpis",
        []
    )

    plan.setdefault(
        "charts",
        []
    )

    plan.setdefault(
        "filters",
        []
    )

    plan.setdefault(
        "insights_to_generate",
        []
    )


    # ========================================================
    # VALID CHART TYPES
    # ========================================================

    valid_charts = []

    for chart in plan["charts"]:

        if not isinstance(
            chart,
            dict
        ):

            continue

        chart_type = str(
            chart.get(
                "type",
                "bar"
            )
        ).lower().strip()


        if chart_type not in SUPPORTED_CHARTS:

            continue


        chart["type"] = (
            chart_type
        )

        chart.setdefault(
            "aggregation",
            "count"
        )

        chart.setdefault(
            "description",
            ""
        )


        valid_charts.append(
            chart
        )


    plan["charts"] = valid_charts


    # ========================================================
    # SCHEMA VALIDATION
    # ========================================================

    if schema:

        tables = schema_columns(
            schema
        )

        validated_charts = []


        for chart in plan["charts"]:

            table = chart.get(
                "table"
            )

            cols = tables.get(
                table,
                []
            )


            # Case-insensitive table recovery

            if not cols:

                for (
                    real_table,
                    real_columns
                ) in tables.items():

                    if (
                        str(real_table).lower()
                        ==
                        str(table).lower()
                    ):

                        table = real_table

                        cols = (
                            real_columns
                        )

                        chart["table"] = (
                            real_table
                        )

                        break


            x_column = chart.get(
                "x_column"
            )

            y_column = chart.get(
                "y_column"
            )


            # Validate X

            if (
                x_column
                and x_column not in cols
            ):

                continue


            # Validate Y

            if (
                y_column
                and y_column not in cols
            ):

                continue


            # Scatter needs X and Y

            if (
                chart["type"]
                == "scatter"
                and (
                    not x_column
                    or not y_column
                )
            ):

                continue


            validated_charts.append(
                chart
            )


        plan["charts"] = (
            validated_charts
        )


    return plan


# ============================================================
# GEMINI DASHBOARD PLANNER
# ============================================================

def _gemini_plan(
    business_type,
    business_goal,
    command,
    schema
):

    client = get_gemini_client()


    prompt = f"""
You are the dashboard planner for NexaPulse AI.

Create a dashboard configuration for the
EXACT USER COMMAND.

Business type:
{business_type}

Business goal:
{business_goal}

User command:
{command}

Available database schema:
{json.dumps(schema, indent=2)}


STRICT RULES:

1. The user command has highest priority.

2. Do NOT use a fixed dashboard template.

3. Use ONLY tables and columns from the schema.

4. Never invent columns.

5. Never invent numerical values.

6. If the user specifies a dimension,
   use that dimension.

7. Churn rate = average of ChurnFlag.

8. Customer count = count.

9. Numeric metrics = average or sum.

10. Scatter charts require numeric X and Y.

11. Return ONLY the requested analysis.

12. Do NOT add unrelated charts.

13. Return valid JSON only.


JSON FORMAT:

{{
    "dashboard_title": "...",

    "description": "...",

    "kpis": [
        {{
            "name": "...",
            "table": "...",
            "column": "...",
            "calculation":
                "count/sum/average/percentage/rate",
            "description": "..."
        }}
    ],

    "charts": [
        {{
            "title": "...",
            "type":
                "bar/line/pie/scatter",
            "table": "...",
            "x_column": "...",
            "y_column": "...",
            "aggregation":
                "count/average/sum",
            "description": "..."
        }}
    ],

    "filters": [
        {{
            "name": "...",
            "table": "...",
            "column": "..."
        }}
    ],

    "insights_to_generate": [
        "..."
    ]
}}
"""


    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )


    try:

        return json.loads(
            clean_json_response(
                response.text
            )
        )

    except json.JSONDecodeError as error:

        raise ValueError(
            "Gemini returned invalid JSON.\n\n"
            + response.text
        ) from error


# ============================================================
# GENERATE DASHBOARD PLAN
# ============================================================

def generate_dashboard_plan(
    business_type,
    business_goal,
    schema,
    dashboard_command=""
):

    command = (
        dashboard_command
        or ""
    ).strip()


    if not command:

        command = (
            business_goal.strip()
            if business_goal
            else
            "Show an executive business overview"
        )


    # ========================================================
    # DETERMINISTIC COMMAND PARSING
    # ========================================================

    intents = _command_intents(
        command,
        schema
    )


    if intents:

        charts = []

        kpis = []


        for intent in intents:

            chart = _intent_to_chart(
                intent
            )

            if chart:

                charts.append(
                    chart
                )


            kpi = _intent_to_kpi(
                intent
            )

            if kpi:

                kpis.append(
                    kpi
                )


        plan = {

            "dashboard_title":
                (
                    "AI Dashboard — "
                    +
                    (
                        business_type.strip()
                        if business_type
                        else
                        "Business Analytics"
                    )
                ),

            "description":
                command,

            "kpis":
                kpis[:4],

            "charts":
                charts[:8],

            "filters":
                [],

            "insights_to_generate":
                [
                    (
                        "What are the key insights "
                        f"from {command}?"
                    )
                ]
        }


        return validate_dashboard_plan(
            plan,
            schema
        )


    # ========================================================
    # GEMINI FOR GENERAL COMMANDS
    # ========================================================

    plan = _gemini_plan(
        business_type,
        business_goal,
        command,
        schema
    )


    return validate_dashboard_plan(
        plan,
        schema
    )


# ============================================================
# COMMAND HELPERS
# ============================================================

def _contains_any(
    text,
    phrases
):

    text = (
        text
        or ""
    ).lower()

    return any(
        phrase.lower()
        in text
        for phrase in phrases
    )


# ============================================================
# CHART MATCHING
# ============================================================

def _chart_matches_command(
    chart,
    command
):

    command = (
        command
        or ""
    ).lower()


    values = " ".join(
        str(
            chart.get(
                key,
                ""
            )
        )
        for key in [
            "name",
            "title",
            "x_column",
            "y_column",
            "description"
        ]
    ).lower()


    tokens = re.findall(
        r"[a-z0-9]+",
        command
    )


    return any(
        token in values
        for token in tokens
        if len(token) > 3
    )


# ============================================================
# RESOLVE REQUESTED CHARTS
# ============================================================

def _resolve_requested_charts(
    command,
    schema
):

    intents = _command_intents(
        command,
        schema
    )


    charts = []


    for intent in intents:

        chart = _intent_to_chart(
            intent
        )

        if chart:

            charts.append(
                chart
            )


    return charts


# ============================================================
# GEMINI OPERATION CLASSIFIER
# ============================================================

def _operation_from_gemini(
    current_plan,
    command,
    schema
):

    client = get_gemini_client()


    prompt = f"""
Return exactly ONE JSON object.

Determine how the user wants to modify
the existing dashboard.

CURRENT DASHBOARD:

{json.dumps(
    current_plan,
    indent=2
)}


USER COMMAND:

{command}


DATABASE SCHEMA:

{json.dumps(
    schema,
    indent=2
)}


Allowed operations:

ADD
REMOVE
REPLACE
CHANGE
SHOW


Return:

{{
    "operation":
        "ADD|REMOVE|REPLACE|CHANGE|SHOW",

    "target":
        "description of existing item",

    "replacement":
        {{
            "title": "...",
            "type":
                "bar/line/pie/scatter",
            "table": "...",
            "x_column": "...",
            "y_column": "...",
            "aggregation":
                "count/average/sum",
            "description": "..."
        }},

    "scope":
        "chart|kpi|filter|all"
}}


If operation is REMOVE,
replacement can be null.

Return JSON only.
"""


    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )


    try:

        return json.loads(
            clean_json_response(
                response.text
            )
        )

    except json.JSONDecodeError as error:

        raise ValueError(
            "Gemini returned invalid modification JSON.\n\n"
            + response.text
        ) from error


# ============================================================
# REMOVE MATCHING CHART
# ============================================================

def _remove_matching(
    items,
    command
):

    if not items:

        return items, False


    text = (
        command
        or ""
    ).lower()


    removed = False

    result = []


    # Dimension aliases

    dimension_aliases = {

        "contract": [
            "contract"
        ],

        "payment": [
            "payment",
            "paymentmethod"
        ],

        "internet": [
            "internet",
            "internetservice"
        ],

        "tenure": [
            "tenure"
        ],

        "monthly": [
            "monthly charges",
            "monthlycharges"
        ],

        "gender": [
            "gender"
        ]
    }


    requested_dimensions = []


    normalized_text = (
        text.replace(
            " ",
            ""
        )
    )


    for (
        key,
        aliases
    ) in dimension_aliases.items():

        for alias in aliases:

            if (
                alias.replace(
                    " ",
                    ""
                )
                in normalized_text
            ):

                requested_dimensions.append(
                    key
                )

                break


    for item in items:

        blob = " ".join(
            str(
                item.get(
                    key,
                    ""
                )
            )
            for key in [
                "name",
                "title",
                "x_column",
                "y_column",
                "description"
            ]
        ).lower().replace(
            " ",
            ""
        )


        match = False


        # Dimension matching

        for dimension in requested_dimensions:

            if dimension in blob:

                match = True

                break


        # General matching

        if not match:

            match = _chart_matches_command(
                item,
                command
            )


        if (
            match
            and not removed
        ):

            removed = True

            continue


        result.append(
            item
        )


    return result, removed


# ============================================================
# APPLY GEMINI OPERATION
# ============================================================

def _apply_operation(
    current_plan,
    operation,
    command,
    schema
):

    plan = copy.deepcopy(
        current_plan
    )


    operation_type = str(
        operation.get(
            "operation",
            "SHOW"
        )
    ).upper()


    requested = (
        _resolve_requested_charts(
            command,
            schema
        )
    )


    replacement = operation.get(
        "replacement"
    )


    # ========================================================
    # ADD / SHOW
    # ========================================================

    if operation_type in {
        "ADD",
        "SHOW"
    }:

        additions = (
            requested
            if requested
            else
            (
                [replacement]
                if isinstance(
                    replacement,
                    dict
                )
                else []
            )
        )


        for chart in additions:

            if not isinstance(
                chart,
                dict
            ):

                continue


            duplicate = any(

                existing.get(
                    "type"
                )
                ==
                chart.get(
                    "type"
                )

                and

                existing.get(
                    "x_column"
                )
                ==
                chart.get(
                    "x_column"
                )

                and

                existing.get(
                    "y_column"
                )
                ==
                chart.get(
                    "y_column"
                )

                for existing
                in plan.get(
                    "charts",
                    []
                )
            )


            if not duplicate:

                plan.setdefault(
                    "charts",
                    []
                ).append(
                    chart
                )


    # ========================================================
    # REMOVE
    # ========================================================

    elif operation_type == "REMOVE":

        plan["charts"], removed = (
            _remove_matching(
                plan.get(
                    "charts",
                    []
                ),
                command
            )
        )


        if (
            not removed
            and
            _contains_any(
                command,
                [
                    "all charts",
                    "all chart"
                ]
            )
        ):

            plan["charts"] = []


    # ========================================================
    # REPLACE / CHANGE
    # ========================================================

    elif operation_type in {
        "REPLACE",
        "CHANGE"
    }:

        plan["charts"], _ = (
            _remove_matching(
                plan.get(
                    "charts",
                    []
                ),
                command
            )
        )


        additions = (
            requested
            if requested
            else
            (
                [replacement]
                if isinstance(
                    replacement,
                    dict
                )
                else []
            )
        )


        for chart in additions:

            if isinstance(
                chart,
                dict
            ):

                plan.setdefault(
                    "charts",
                    []
                ).append(
                    chart
                )


    return plan


# ============================================================
# MODIFY DASHBOARD PLAN
# ============================================================

def modify_dashboard_plan(
    current_plan,
    modification_command,
    schema
):

    """
    Modify the EXISTING dashboard using
    a natural-language command.
    """

    # --------------------------------------------------------
    # VALIDATE INPUT
    # --------------------------------------------------------

    if not isinstance(
        current_plan,
        dict
    ):

        raise ValueError(
            "current_plan must be a dictionary."
        )


    command = (
        modification_command
        or ""
    ).strip()


    # --------------------------------------------------------
    # EMPTY COMMAND
    # --------------------------------------------------------

    if not command:

        return validate_dashboard_plan(
            copy.deepcopy(
                current_plan
            ),
            schema
        )


    # --------------------------------------------------------
    # COPY CURRENT PLAN
    # --------------------------------------------------------

    plan = copy.deepcopy(
        current_plan
    )


    plan.setdefault(
        "dashboard_title",
        "NexaPulse AI Dashboard"
    )

    plan.setdefault(
        "description",
        ""
    )

    plan.setdefault(
        "kpis",
        []
    )

    plan.setdefault(
        "charts",
        []
    )

    plan.setdefault(
        "filters",
        []
    )

    plan.setdefault(
        "insights_to_generate",
        [])


    command_lower = command.lower()


    # ========================================================
    # REMOVE ALL
    # ========================================================

    if (
        "remove all charts"
        in command_lower

        or

        "delete all charts"
        in command_lower

        or

        "remove every chart"
        in command_lower
    ):

        plan["charts"] = []


    # ========================================================
    # REMOVE / DELETE
    # ========================================================

    elif (
        "remove"
        in command_lower

        or

        "delete"
        in command_lower
    ):

        plan["charts"], _ = (
            _remove_matching(
                plan["charts"],
                command
            )
        )


    # ========================================================
    # REPLACE / CHANGE
    # ========================================================

    elif (
        "replace"
        in command_lower

        or

        "change"
        in command_lower
    ):

        # Remove old chart

        plan["charts"], _ = (
            _remove_matching(
                plan["charts"],
                command
            )
        )


        # Find replacement

        requested_charts = (
            _resolve_requested_charts(
                command,
                schema
            )
        )


        for chart in requested_charts:

            if isinstance(
                chart,
                dict
            ):

                plan["charts"].append(
                    chart
                )


        # If deterministic parser did not
        # understand replacement,
        # use Gemini.

        if not requested_charts:

            try:

                operation = (
                    _operation_from_gemini(
                        plan,
                        command,
                        schema
                    )
                )


                plan = _apply_operation(
                    plan,
                    operation,
                    command,
                    schema
                )

            except Exception:

                # Keep existing dashboard
                # instead of crashing.

                pass


    # ========================================================
    # ADD / SHOW / DISPLAY
    # ========================================================

    elif (
        "add"
        in command_lower

        or

        "show"
        in command_lower

        or

        "display"
        in command_lower
    ):

        requested_charts = (
            _resolve_requested_charts(
                command,
                schema
            )
        )


        for chart in requested_charts:

            if not isinstance(
                chart,
                dict
            ):

                continue


            duplicate = any(

                existing.get(
                    "type"
                )
                ==
                chart.get(
                    "type"
                )

                and

                existing.get(
                    "x_column"
                )
                ==
                chart.get(
                    "x_column"
                )

                and

                existing.get(
                    "y_column"
                )
                ==
                chart.get(
                    "y_column"
                )

                for existing
                in plan["charts"]
            )


            if not duplicate:

                plan["charts"].append(
                    chart
                )


        # If parser didn't understand
        # the command, use Gemini.

        if not requested_charts:

            try:

                operation = (
                    _operation_from_gemini(
                        plan,
                        command,
                        schema
                    )
                )


                plan = _apply_operation(
                    plan,
                    operation,
                    command,
                    schema
                )

            except Exception:

                pass


    # ========================================================
    # AMBIGUOUS COMMAND
    # ========================================================

    else:

        try:

            operation = (
                _operation_from_gemini(
                    plan,
                    command,
                    schema
                )
            )


            plan = _apply_operation(
                plan,
                operation,
                command,
                schema
            )

        except Exception:

            # Do not crash the application.

            pass


    # ========================================================
    # UPDATE DESCRIPTION
    # ========================================================

    plan["description"] = (
        "Dashboard modified using AI command: "
        + command
    )


    plan["_last_ai_operation"] = (
        command
    )


    # ========================================================
    # FINAL VALIDATION
    # ========================================================

    return validate_dashboard_plan(
        plan,
        schema
    )


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    print("=" * 60)

    print(
        "NEXAPULSE AI - DASHBOARD AI SERVICE"
    )

    print("=" * 60)


    print(
        "Environment:"
    )

    print(
        ENV_FILE
    )


    print()


    print(
        "Gemini API key loaded:",
        bool(
            os.getenv(
                "GEMINI_API_KEY"
            )
        )
    )


    print()


    print(
        "generate_dashboard_plan:",
        callable(
            generate_dashboard_plan
        )
    )


    print(
        "modify_dashboard_plan:",
        callable(
            modify_dashboard_plan
        )
    )
    print("=" * 60)