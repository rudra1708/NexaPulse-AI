import streamlit as st

from utils.database import (
    get_customers,
    get_sales,
    get_reviews
)


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="NexaPulse AI | Database Test",
    page_icon="⚡",
    layout="wide"
)


# ============================================================
# TITLE
# ============================================================

st.title("NexaPulse AI")
st.subheader("Database Connection Test")


# ============================================================
# LOAD DATA
# ============================================================

try:

    customers = get_customers()
    sales = get_sales()
    marketing = get_reviews()


    # ========================================================
    # SUCCESS
    # ========================================================

    st.success(
        "SQLite database connected successfully!"
    )


    # ========================================================
    # KPI CARDS
    # ========================================================

    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "Customers",
            len(customers)
        )


    with col2:

        st.metric(
            "Sales Records",
            len(sales)
        )


    with col3:

        st.metric(
            "Reviews Records",
            len(reviews)
        )


    # ========================================================
    # CUSTOMERS
    # ========================================================

    st.header("Customers")

    st.dataframe(
        customers.head(10),
        use_container_width=True
    )


    # ========================================================
    # SALES
    # ========================================================

    st.header("Sales")

    st.dataframe(
        sales.head(10),
        use_container_width=True
    )


    # ========================================================
    # REVIEWS
    # ========================================================

    st.header("Reviews")

    st.dataframe(
        reviews.head(10),
        use_container_width=True
    )


except Exception as error:

    st.error(
        f"Database connection failed: {error}"
    )