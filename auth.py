import sqlite3
import hashlib
import secrets
from datetime import datetime, timedelta

AUTH_DB = "career_users.db"


def create_users_table():
    conn = sqlite3.connect(AUTH_DB)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            trial_start TEXT,
            trial_expiry TEXT,
            subscription_status TEXT DEFAULT 'trial',
            subscription_plan TEXT DEFAULT 'professional',
            stripe_customer_id TEXT,
            stripe_subscription_id TEXT,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def hash_password(password, salt):
    return hashlib.sha256((password + salt).encode()).hexdigest()


def register_user(email, password):
    salt = secrets.token_hex(16)
    password_hash = hash_password(password, salt)

    trial_start = datetime.now()
    trial_expiry = trial_start + timedelta(days=5)

    role = "admin" if email.lower() == "admin@taemintech.com" else "user"

    conn = sqlite3.connect(AUTH_DB)
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO users (
                email,
                password_hash,
                salt,
                role,
                trial_start,
                trial_expiry,
                subscription_status,
                subscription_plan,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            email,
            password_hash,
            salt,
            role,
            trial_start.strftime("%Y-%m-%d %H:%M:%S"),
            trial_expiry.strftime("%Y-%m-%d %H:%M:%S"),
            "trial",
            "professional",
            trial_start.strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()
        return True, "User registered successfully. Your 5-day trial has started."

    except sqlite3.IntegrityError:
        return False, "Email already exists."

    finally:
        conn.close()


def login_user(email, password):
    conn = sqlite3.connect(AUTH_DB)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            email,
            password_hash,
            salt,
            role,
            subscription_status,
            subscription_plan,
            trial_start,
            trial_expiry
        FROM users
        WHERE email = ?
    """, (email,))

    user = cursor.fetchone()
    conn.close()

    if not user:
        return False, None, "Invalid email or password."

    (
        user_id,
        user_email,
        stored_hash,
        salt,
        role,
        subscription_status,
        subscription_plan,
        trial_start,
        trial_expiry
    ) = user

    password_hash = hash_password(password, salt)

    if password_hash == stored_hash:
        return True, {
            "id": user_id,
            "email": user_email,
            "role": role,
            "subscription_status": subscription_status,
            "subscription_plan": subscription_plan,
            "trial_start": trial_start,
            "trial_expiry": trial_expiry
        }, "Login successful."

    return False, None, "Invalid email or password."


def is_paid_user(user):
    return user.get("subscription_status") == "active"


def is_admin(user):
    return user.get("role") == "admin"


def get_trial_days_remaining(user):
    trial_expiry = user.get("trial_expiry")

    if not trial_expiry:
        return 0

    expiry_date = datetime.strptime(trial_expiry, "%Y-%m-%d %H:%M:%S")
    remaining = expiry_date - datetime.now()

    if remaining.days < 0:
        return 0

    return remaining.days + 1


def is_trial_active(user):
    if user.get("subscription_status") != "trial":
        return False

    return get_trial_days_remaining(user) > 0


def has_access(user):
    if is_admin(user):
        return True

    if is_paid_user(user):
        return True

    if is_trial_active(user):
        return True

    return False


def get_all_users():
    conn = sqlite3.connect(AUTH_DB)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            email,
            role,
            subscription_status,
            subscription_plan,
            trial_start,
            trial_expiry,
            created_at
        FROM users
        ORDER BY created_at DESC
    """)

    users = cursor.fetchall()
    conn.close()

    return users