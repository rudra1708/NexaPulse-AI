import requests


# ============================================================
# API CONFIGURATION
# ============================================================

API_URL = "http://127.0.0.1:8000"


# ============================================================
# CUSTOMER KPI
# ============================================================

def get_customer_kpis():

    response = requests.get(
        f"{API_URL}/kpi/customers",
        timeout=10
    )

    response.raise_for_status()

    return response.json()


# ============================================================
# CUSTOMER
# ============================================================

def get_customer(customer_id):

    response = requests.get(
        f"{API_URL}/customers/{customer_id}",
        timeout=10
    )

    response.raise_for_status()

    return response.json()


# ============================================================
# CHURN PREDICTION
# ============================================================

def get_churn_prediction(customer_id):

    response = requests.get(
        f"{API_URL}/ml/churn/{customer_id}",
        timeout=30
    )

    response.raise_for_status()

    return response.json()


# ============================================================
# CUSTOMER SEGMENT
# ============================================================

def get_customer_segment(customer_id):

    response = requests.get(
        f"{API_URL}/ml/segments/{customer_id}",
        timeout=30
    )

    response.raise_for_status()

    return response.json()


# ============================================================
# ALL SEGMENTS
# ============================================================

def get_all_segments():

    response = requests.get(
        f"{API_URL}/ml/segments",
        timeout=30
    )

    response.raise_for_status()

    return response.json()


# ============================================================
# GENERATIVE AI
# ============================================================

def generate_ai_insight(
    question,
    business_data
):

    try:

        response = requests.post(
            f"{API_URL}/ai/insight",

            json={
                "question": question,
                "business_data": business_data
            },

            timeout=90
        )

        # ----------------------------------------------------
        # Gemini quota
        # ----------------------------------------------------

        if response.status_code == 429:

            return {
                "status": "quota",
                "source": "api",
                "message": (
                    "Gemini API quota is currently "
                    "unavailable."
                )
            }

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:

        return {
            "status": "error",
            "source": "api",
            "message": (
                "The AI request timed out. "
                "Please try again."
            )
        }

    except requests.exceptions.ConnectionError:

        return {
            "status": "error",
            "source": "api",
            "message": (
                "Unable to connect to the NexaPulse "
                "AI backend."
            )
        }

    except requests.exceptions.HTTPError as e:

        return {
            "status": "error",
            "source": "api",
            "message": str(e)
        }

    except Exception as e:

        return {
            "status": "error",
            "source": "api",
            "message": str(e)
        }
# ============================================================
# SALES ANALYTICS
# ============================================================

def get_sales_analytics():

    response = requests.get(
        f"{API_URL}/analytics/sales",
        timeout=30
    )

    response.raise_for_status()

    return response.json()


# ============================================================
# REPORT SUMMARY
# ============================================================

def get_report_summary():

    response = requests.get(
        f"{API_URL}/reports/summary",
        timeout=30
    )

    response.raise_for_status()

    return response.json()