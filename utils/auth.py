import sqlite3
import hashlib
import secrets
import hmac
import re
import streamlit as st

from pathlib import Path
from datetime import datetime, timedelta


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "backend" / "nexapulse.db"

PBKDF2_ITERATIONS = 300_000
RESET_CODE_EXPIRY_MINUTES = 10


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_connection():
    """Create a connection to the NexaPulse SQLite database."""

    conn = sqlite3.connect(
        str(DB_PATH),
        timeout=30
    )

    conn.row_factory = sqlite3.Row

    return conn


# ============================================================
# INITIALIZE AUTHENTICATION TABLES
# ============================================================

def init_auth_db():
    """Create authentication tables if they do not exist."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            is_active INTEGER NOT NULL DEFAULT 1,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS password_resets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            code_hash TEXT NOT NULL,
            expires_at TEXT NOT NULL,
            used INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id)
                REFERENCES users(id)
                ON DELETE CASCADE
        )
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS
        idx_users_email
        ON users(email)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS
        idx_password_resets_user
        ON password_resets(user_id)
    """)

    conn.commit()
    conn.close()


# ============================================================
# EMAIL VALIDATION
# ============================================================

def valid_email(email: str) -> bool:
    """Validate an email address."""

    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    return re.match(
        pattern,
        email.strip()
    ) is not None


# ============================================================
# PASSWORD VALIDATION
# ============================================================

def validate_password(password: str):
    """Validate password strength."""

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    if not any(char.isupper() for char in password):
        return False, "Password must contain at least one uppercase letter."

    if not any(char.islower() for char in password):
        return False, "Password must contain at least one lowercase letter."

    if not any(char.isdigit() for char in password):
        return False, "Password must contain at least one number."

    return True, ""


# ============================================================
# HASH PASSWORD
# ============================================================

def hash_password(password: str) -> str:
    """Hash password using PBKDF2-HMAC-SHA256."""

    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS
    )

    return (
        f"pbkdf2_sha256$"
        f"{PBKDF2_ITERATIONS}$"
        f"{salt.hex()}$"
        f"{password_hash.hex()}"
    )


# ============================================================
# VERIFY PASSWORD
# ============================================================

def verify_password(
    password: str,
    stored_hash: str
) -> bool:
    """Verify a password against the stored hash."""

    try:
        algorithm, iterations, salt_hex, hash_hex = (
            stored_hash.split("$")
        )

        if algorithm != "pbkdf2_sha256":
            return False

        iterations = int(iterations)

        salt = bytes.fromhex(salt_hex)

        expected_hash = bytes.fromhex(hash_hex)

        actual_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            iterations
        )

        return hmac.compare_digest(
            actual_hash,
            expected_hash
        )

    except Exception:
        return False


# ============================================================
# REGISTER USER
# ============================================================

def register_user(
    full_name: str,
    email: str,
    password: str
):
    """Register a new NexaPulse user."""

    full_name = full_name.strip()
    email = email.strip().lower()

    if not full_name:
        return False, "Please enter your full name."

    if not valid_email(email):
        return False, "Please enter a valid email address."

    valid, message = validate_password(password)

    if not valid:
        return False, message

    password_hash = hash_password(password)

    now = datetime.utcnow().isoformat()

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO users (
                full_name,
                email,
                password_hash,
                is_active,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, 1, ?, ?)
            """,
            (
                full_name,
                email,
                password_hash,
                now,
                now
            )
        )

        conn.commit()

        return True, "Account created successfully."

    except sqlite3.IntegrityError:
        return False, "An account with this email already exists."

    except sqlite3.Error:
        return False, "Unable to create the account."

    finally:
        conn.close()


# ============================================================
# AUTHENTICATE USER
# ============================================================

def authenticate_user(
    email: str,
    password: str
):
    """Authenticate a user from SQLite."""

    email = email.strip().lower()

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            SELECT
                id,
                full_name,
                email,
                password_hash,
                is_active
            FROM users
            WHERE email = ?
            LIMIT 1
            """,
            (email,)
        )

        user = cursor.fetchone()

    finally:
        conn.close()

    if user is None:
        return None

    if user["is_active"] != 1:
        return None

    if not verify_password(
        password,
        user["password_hash"]
    ):
        return None

    return {
        "id": user["id"],
        "full_name": user["full_name"],
        "email": user["email"]
    }


# ============================================================
# FIND USER
# ============================================================

def get_user_by_email(email: str):

    email = email.strip().lower()

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            SELECT
                id,
                full_name,
                email,
                is_active,
                created_at
            FROM users
            WHERE email = ?
            LIMIT 1
            """,
            (email,)
        )

        user = cursor.fetchone()

    finally:
        conn.close()

    if user is None:
        return None

    return dict(user)


# ============================================================
# CREATE PASSWORD RESET CODE
# ============================================================

def create_password_reset(email: str):
    """
    Create a temporary six-digit password reset code.
    Only the hash is stored in the database.
    """

    email = email.strip().lower()

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            SELECT id
            FROM users
            WHERE email = ?
            AND is_active = 1
            LIMIT 1
            """,
            (email,)
        )

        user = cursor.fetchone()

        if user is None:
            return None

        # Invalidate previous reset codes
        cursor.execute(
            """
            UPDATE password_resets
            SET used = 1
            WHERE user_id = ?
            AND used = 0
            """,
            (user["id"],)
        )

        # Generate six-digit code
        code = f"{secrets.randbelow(1_000_000):06d}"

        code_hash = hash_password(code)

        created_at = datetime.utcnow()

        expires_at = (
            created_at +
            timedelta(minutes=RESET_CODE_EXPIRY_MINUTES)
        )

        cursor.execute(
            """
            INSERT INTO password_resets (
                user_id,
                code_hash,
                expires_at,
                used,
                created_at
            )
            VALUES (?, ?, ?, 0, ?)
            """,
            (
                user["id"],
                code_hash,
                expires_at.isoformat(),
                created_at.isoformat()
            )
        )

        conn.commit()

        return code

    finally:
        conn.close()


# ============================================================
# RESET PASSWORD
# ============================================================

def reset_password(
    email: str,
    reset_code: str,
    new_password: str
):
    """Reset password using the latest valid reset code."""

    email = email.strip().lower()
    reset_code = reset_code.strip()

    valid, message = validate_password(
        new_password
    )

    if not valid:
        return False, message

    if (
        not reset_code.isdigit()
        or len(reset_code) != 6
    ):
        return False, "Reset code must contain 6 digits."

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            SELECT
                password_resets.id,
                password_resets.user_id,
                password_resets.code_hash,
                password_resets.expires_at,
                password_resets.used
            FROM password_resets

            INNER JOIN users
                ON users.id = password_resets.user_id

            WHERE users.email = ?

            ORDER BY password_resets.id DESC

            LIMIT 1
            """,
            (email,)
        )

        reset = cursor.fetchone()

        if reset is None:
            return False, "Invalid or expired reset code."

        if reset["used"] == 1:
            return False, "This reset code has already been used."

        try:
            expires_at = datetime.fromisoformat(
                reset["expires_at"]
            )

            if datetime.utcnow() > expires_at:
                return False, "This reset code has expired."

        except Exception:
            return False, "Invalid reset request."

        if not verify_password(
            reset_code,
            reset["code_hash"]
        ):
            return False, "Invalid or expired reset code."

        new_password_hash = hash_password(
            new_password
        )

        now = datetime.utcnow().isoformat()

        cursor.execute(
            """
            UPDATE users
            SET
                password_hash = ?,
                updated_at = ?
            WHERE id = ?
            """,
            (
                new_password_hash,
                now,
                reset["user_id"]
            )
        )

        cursor.execute(
            """
            UPDATE password_resets
            SET used = 1
            WHERE id = ?
            """,
            (reset["id"],)
        )

        conn.commit()

        return True, "Password reset successfully."

    except sqlite3.Error:
        conn.rollback()
        return False, "Unable to reset the password."

    finally:
        conn.close()


# ============================================================
# STREAMLIT SESSION INITIALIZATION
# ============================================================

def initialize_session():

    defaults = {
        "authenticated": False,
        "user_id": None,
        "user_email": "",
        "user_name": "",
        "theme": "dark",
        "sidebar_open": True,
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


# ============================================================
# LOGIN SESSION
# ============================================================

def login_user(user):

    initialize_session()

    st.session_state.authenticated = True
    st.session_state.user_id = user["id"]
    st.session_state.user_email = user["email"]
    st.session_state.user_name = user["full_name"]


# ============================================================
# LOGOUT
# ============================================================

def logout_user():

    initialize_session()

    st.session_state.authenticated = False
    st.session_state.user_id = None
    st.session_state.user_email = ""
    st.session_state.user_name = ""

    for key in [
        "login_email",
        "login_password",
        "remember_me"
    ]:
        if key in st.session_state:
            del st.session_state[key]

    st.rerun()


# ============================================================
# AUTHENTICATION CHECK
# ============================================================

def is_authenticated():

    initialize_session()

    return st.session_state.get(
        "authenticated",
        False
    )


# ============================================================
# USER PROFILE
# ============================================================

def render_user_profile():

    initialize_session()

    user_name = st.session_state.get(
        "user_name",
        "User"
    )

    user_email = st.session_state.get(
        "user_email",
        ""
    )

    with st.sidebar:

        st.markdown(
            f"""
            <div style="
                padding:12px;
                margin-bottom:12px;
                border:1px solid #1d3044;
                border-radius:12px;
                background:rgba(255,255,255,0.02);
            ">

                <div style="
                    color:#ffffff;
                    font-weight:700;
                    font-size:14px;
                ">
                    {user_name}
                </div>

                <div style="
                    color:#71869b;
                    font-size:11px;
                    margin-top:4px;
                ">
                    {user_email}
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button(
            "🚪 Logout",
            key="global_logout",
            use_container_width=True
        ):
            logout_user()