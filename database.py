import sqlite3
from datetime import datetime

DB_NAME = "career_ai_assistant.db"


# =========================================
# Create Database Table
# =========================================

def create_table():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT,
            job_title TEXT,
            job_link TEXT,
            application_status TEXT,
            application_notes TEXT,
            target_role TEXT,
            resume_analysis TEXT,
            cover_letter TEXT,
            application_answers TEXT,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


# =========================================
# Save Application
# =========================================

def save_application(
    company_name,
    job_title,
    job_link,
    application_status,
    application_notes,
    target_role,
    resume_analysis,
    cover_letter,
    application_answers
):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO applications (
            company_name,
            job_title,
            job_link,
            application_status,
            application_notes,
            target_role,
            resume_analysis,
            cover_letter,
            application_answers,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        company_name,
        job_title,
        job_link,
        application_status,
        application_notes,
        target_role,
        resume_analysis,
        cover_letter,
        application_answers,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


# =========================================
# Get All Applications
# =========================================

def get_all_applications():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            company_name,
            job_title,
            job_link,
            application_status,
            application_notes,
            target_role,
            created_at
        FROM applications
        ORDER BY created_at DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


# =========================================
# Get Application By ID
# =========================================

def get_application_by_id(application_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            company_name,
            job_title,
            job_link,
            application_status,
            application_notes,
            target_role,
            resume_analysis,
            cover_letter,
            application_answers,
            created_at
        FROM applications
        WHERE id = ?
    """, (application_id,))

    row = cursor.fetchone()

    conn.close()

    return row


# =========================================
# Update Application Status
# =========================================

def update_application_status(application_id, new_status):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE applications
        SET application_status = ?
        WHERE id = ?
    """, (
        new_status,
        application_id
    ))

    conn.commit()
    conn.close()


# =========================================
# Delete Application
# =========================================

def delete_application(application_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM applications
        WHERE id = ?
    """, (application_id,))

    conn.commit()
    conn.close()