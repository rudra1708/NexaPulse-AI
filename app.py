import streamlit as st
import time
from pathlib import Path

from utils.auth import (
    init_auth_db,
    initialize_session,
    valid_email,
    authenticate_user,
    register_user,
    create_password_reset,
    reset_password,
    login_user,
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="NexaPulse AI | Login",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# INITIALIZE AUTHENTICATION
# ============================================================

init_auth_db()

initialize_session()


# ============================================================
# LOAD CSS
# ============================================================

def load_css():

    css_path = (
        Path(__file__).parent /
        "css" /
        "login.css"
    )

    if not css_path.exists():

        st.error(
            f"CSS file not found: {css_path}"
        )

        return

    with open(
        css_path,
        "r",
        encoding="utf-8"
    ) as css_file:

        css = css_file.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )


load_css()


# ============================================================
# THEME FUNCTIONS
# ============================================================

def change_theme():

    if st.session_state.theme == "dark":

        st.session_state.theme = "light"

    else:

        st.session_state.theme = "dark"


# ============================================================
# PAGE NAVIGATION
# ============================================================

def go_to_page(page):

    try:

        page_path = (
            Path(__file__).parent /
            page
        )

        if page_path.exists():

            st.switch_page(str(page_path))

        else:

            st.error(
                f"Page not found: {page_path}"
            )

    except Exception as error:

        st.error(
            f"Unable to open page: {error}"
        )


# ============================================================
# ALREADY AUTHENTICATED
# ============================================================

if st.session_state.authenticated:

    st.switch_page(
        "pages/1_Home_Dashboard.py"
    )


# ============================================================
# THEME
# ============================================================

theme_class = (
    "dark-theme"
    if st.session_state.theme == "dark"
    else "light-theme"
)

st.markdown(
    f'<div class="{theme_class}"></div>',
    unsafe_allow_html=True
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div class="sidebar-brand">

        <div class="sidebar-logo">
                ⚡
        </div>

        <div>

        <div class="sidebar-brand-name">
                    NEXA<span>PULSE</span>
        </div>
        <div class="sidebar-brand-subtitle">
                    AI BUSINESS INTELLIGENCE
        </div>
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    # --------------------------------------------------------
    # NAVIGATION DISABLED UNTIL LOGIN
    # --------------------------------------------------------

    st.markdown(
        """
        <div class="sidebar-section-title">
            MAIN NAVIGATION
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption(
        "Sign in to access the NexaPulse AI modules."
    )

    # --------------------------------------------------------
    # APPEARANCE
    # --------------------------------------------------------

    st.markdown("---")

    st.markdown(
        """
        <div class="sidebar-section-title">
            APPEARANCE
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.session_state.theme == "dark":

        theme_text = "🌙  Dark Theme"

    else:

        theme_text = "☀️  Light Theme"

    if st.button(
        theme_text,
        key="theme_button",
        use_container_width=True
    ):

        change_theme()

        st.rerun()

    # --------------------------------------------------------
    # SIDEBAR FOOTER
    # --------------------------------------------------------

    st.markdown(
        """
        <div class="sidebar-footer">
        <div class="online-status">
        <span class="online-dot"></span>
                System Online
        </div>
        <div class="version">
                NexaPulse AI v1.0
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# TOP HEADER
# ============================================================

st.markdown(
    """
    <div class="top-header">

    <div class="top-header-left">

    <div class="menu-icon">
                ☰
    </div>

    <div class="top-brand">
                NEXA<span>PULSE</span> AI
    </div>
    </div>
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# MAIN LAYOUT
# ============================================================

left, right = st.columns(
    [1.15, 0.85],
    gap="large"
)


# ============================================================
# LEFT SIDE
# ============================================================

with left:

    st.markdown(
        """
        <div class="left-content">

        <div class="hero-brand">
                NEXA<span>PULSE</span> AI
        </div>

        <div class="feature-container">

        <div class="feature">
                    CRM Analytics
        </div>

        <div class="feature">
                    Sales Intelligence
        </div>

        <div class="feature">
                    ML Predictions
        </div>

        <div class="feature">
                    Customer Analytics
        </div>

        <div class="feature">
                    AI Insights
        </div>

        <div class="feature">
                    Smart Reports
        </div>

        <div class="feature">
                    NLP Analytics
        </div>

        <div class="feature">
                    Gesture Control
        </div>
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# RIGHT SIDE
# ============================================================

with right:

    st.markdown(
        """
        <div class="login-card">

        <div class="login-icon">
                ⚡
        </div>

        <div class="login-title">
                Welcome
        </div>

        <div class="login-subtitle">
                Sign in to access your NexaPulse AI dashboard.
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )


    # ========================================================
    # AUTHENTICATION TABS
    # ========================================================

    login_tab, register_tab, forgot_tab = st.tabs(
        [
            "SIGN IN",
            "CREATE ACCOUNT",
            "FORGOT PASSWORD"
        ]
    )


    # ========================================================
    # LOGIN
    # ========================================================

    with login_tab:

        st.markdown(
            "### Sign in"
        )

        email = st.text_input(
            "Email Address",
            placeholder="Enter your business email",
            key="login_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter your password",
            key="login_password"
        )

        remember = st.checkbox(
            "Remember me",
            key="remember_me"
        )

        sign_in = st.button(
            "SIGN IN  →",
            key="sign_in_button",
            use_container_width=True
        )

        if sign_in:

            email_clean = (
                email.strip().lower()
            )

            # ------------------------------------------------
            # VALIDATION
            # ------------------------------------------------

            if not email_clean:

                st.error(
                    "Please enter your email address."
                )

            elif not valid_email(email_clean):

                st.error(
                    "Please enter a valid email address."
                )

            elif not password:

                st.error(
                    "Please enter your password."
                )

            else:

                try:

                    user = authenticate_user(
                        email_clean,
                        password
                    )

                    if user is None:

                        st.error(
                            "Invalid email or password."
                        )

                    else:

                        login_user(user)

                        st.success(
                            f"Welcome, {user['full_name']}."
                        )

                        time.sleep(0.5)

                        st.switch_page(
                            "pages/1_Home_Dashboard.py"
                        )

                except Exception:

                    st.error(
                        "Unable to process login. "
                        "Please try again."
                    )


    # ========================================================
    # REGISTRATION
    # ========================================================

    with register_tab:

        st.markdown(
            "### Create your account"
        )

        full_name = st.text_input(
            "Full Name",
            placeholder="Enter your full name",
            key="register_name"
        )

        register_email = st.text_input(
            "Email Address",
            placeholder="Enter your email",
            key="register_email"
        )

        register_password = st.text_input(
            "Password",
            type="password",
            placeholder="Minimum 8 characters",
            key="register_password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            placeholder="Re-enter your password",
            key="register_confirm_password"
        )

        st.caption(
            "8+ characters • uppercase • lowercase • number"
        )

        create_account = st.button(
            "CREATE ACCOUNT  →",
            key="create_account_button",
            use_container_width=True
        )

        if create_account:

            if not full_name.strip():

                st.error(
                    "Please enter your full name."
                )

            elif not register_email.strip():

                st.error(
                    "Please enter your email address."
                )

            elif not valid_email(
                register_email
            ):

                st.error(
                    "Please enter a valid email address."
                )

            elif (
                register_password !=
                confirm_password
            ):

                st.error(
                    "Passwords do not match."
                )

            else:

                try:

                    success, message = register_user(
                        full_name,
                        register_email,
                        register_password
                    )

                    if success:

                        st.success(
                            message
                        )

                        st.info(
                            "You can now use the SIGN IN tab."
                        )

                    else:

                        st.error(
                            message
                        )

                except Exception:

                    st.error(
                        "Unable to create your account."
                    )


    # ========================================================
    # FORGOT PASSWORD
    # ========================================================

    with forgot_tab:

        st.markdown(
            "### Reset your password"
        )

        reset_email = st.text_input(
            "Registered Email",
            placeholder="Enter your registered email",
            key="reset_email"
        )

        request_reset = st.button(
            "GENERATE RESET CODE",
            key="request_reset_button",
            use_container_width=True
        )

        if request_reset:

            if not reset_email.strip():

                st.error(
                    "Please enter your email address."
                )

            elif not valid_email(
                reset_email
            ):

                st.error(
                    "Please enter a valid email address."
                )

            else:

                try:

                    code = create_password_reset(
                        reset_email
                    )

                    # ------------------------------------------------
                    # Development mode
                    # ------------------------------------------------

                    if code:

                        st.session_state[
                            "development_reset_code"
                        ] = code

                        st.session_state[
                            "development_reset_email"
                        ] = reset_email.strip().lower()

                        st.success(
                            "A password reset request has been created."
                        )

                        st.warning(
                            "Development mode: "
                            "your reset code is shown below."
                        )

                        st.code(
                            code,
                            language=None
                        )

                        st.caption(
                            "This code expires in 10 minutes."
                        )

                    else:

                        # Same response regardless of account existence.
                        st.success(
                            "If an account exists for this email, "
                            "a reset code has been generated."
                        )

                except Exception:

                    st.error(
                        "Unable to create the reset request."
                    )


        st.markdown("---")

        st.markdown(
            "### Enter reset code"
        )

        reset_code = st.text_input(
            "6-Digit Reset Code",
            placeholder="Enter your reset code",
            max_chars=6,
            key="reset_code"
        )

        new_password = st.text_input(
            "New Password",
            type="password",
            placeholder="Enter your new password",
            key="new_password"
        )

        confirm_new_password = st.text_input(
            "Confirm New Password",
            type="password",
            placeholder="Re-enter your new password",
            key="confirm_new_password"
        )

        reset_button = st.button(
            "RESET PASSWORD",
            key="reset_password_button",
            use_container_width=True
        )

        if reset_button:

            if not reset_email.strip():

                st.error(
                    "Please enter your registered email."
                )

            elif not reset_code.strip():

                st.error(
                    "Please enter your reset code."
                )

            elif not new_password:

                st.error(
                    "Please enter your new password."
                )

            elif (
                new_password !=
                confirm_new_password
            ):

                st.error(
                    "Passwords do not match."
                )

            else:

                try:

                    success, message = reset_password(
                        reset_email,
                        reset_code,
                        new_password
                    )

                    if success:

                        st.success(
                            message
                        )

                        # Clear development reset information
                        st.session_state.pop(
                            "development_reset_code",
                            None
                        )

                        st.session_state.pop(
                            "development_reset_email",
                            None
                        )

                    else:

                        st.error(
                            message
                        )

                except Exception:

                    st.error(
                        "Unable to reset the password."
                    )


    # ========================================================
    # SOCIAL LOGIN PLACEHOLDERS
    # ========================================================

    st.markdown(
        """
        <div class="divider">
            <span>OR CONTINUE WITH</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    c_left, google, linkedin, facebook, c_right = (
        st.columns([1, 1, 1, 1, 1])
    )

    with google:

        if st.button(
            "G",
            key="google_login",
            help="Continue with Google"
        ):

            st.info(
                "Google authentication is not configured yet."
            )

    with linkedin:

        if st.button(
            "in",
            key="linkedin_login",
            help="Continue with LinkedIn"
        ):

            st.info(
                "LinkedIn authentication is not configured yet."
            )

    with facebook:

        if st.button(
            "f",
            key="facebook_login",
            help="Continue with Facebook"
        ):

            st.info(
                "Facebook authentication is not configured yet."
            )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div style="
        text-align:center;
        margin-top:35px;
        color:#60758a;
        font-size:12px;
        
    ">
        NexaPulse AI • Intelligent Business Intelligence
        & Customer Decision Platform
    </div>
    """,
    unsafe_allow_html=True
)