
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "leads.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT,
            phone TEXT,
            company TEXT,
            interest TEXT,
            source TEXT,
            priority TEXT DEFAULT 'Medium',
            score INTEGER DEFAULT 0,
            status TEXT DEFAULT 'New',
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_contacted TEXT,
            next_followup TEXT,
            urgency TEXT DEFAULT 'Medium',
            budget_confirmed TEXT DEFAULT 'No',
            interest_level TEXT DEFAULT 'Medium',
            decision_maker TEXT DEFAULT 'No'
        )
    """)

    # Safely add new columns to an existing database
    cursor.execute("PRAGMA table_info(leads)")
    existing_columns = {
        column[1] for column in cursor.fetchall()
    }

    new_columns = {
        "urgency": "TEXT DEFAULT 'Medium'",
        "budget_confirmed": "TEXT DEFAULT 'No'",
        "interest_level": "TEXT DEFAULT 'Medium'",
        "decision_maker": "TEXT DEFAULT 'No'"
    }

    for column, definition in new_columns.items():

        if column not in existing_columns:

            cursor.execute(
                f"ALTER TABLE leads ADD COLUMN {column} {definition}"
            )
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS followup_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id INTEGER NOT NULL,
            message_type TEXT NOT NULL,
            message_content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (lead_id) REFERENCES leads(id)
        )
    """)

    conn.commit()
    conn.close()


def add_lead(
    name, email, phone, company, interest,
    source, notes, next_followup,
    urgency, budget_confirmed,
    interest_level, decision_maker,
    score, priority
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO leads (
            name, email, phone, company, interest,
            source, notes, next_followup,
            urgency, budget_confirmed,
            interest_level, decision_maker,
            score, priority
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        name, email, phone, company, interest,
        source, notes, next_followup,
        urgency, budget_confirmed,
        interest_level, decision_maker,
        score, priority
    ))

    conn.commit()
    conn.close()


def get_all_leads():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id, name, email, phone, company,
            interest, source, priority, score,
            status, notes, created_at,
            last_contacted, next_followup,
            urgency, budget_confirmed,
            interest_level, decision_maker
        FROM leads
        ORDER BY id DESC
    """)

    leads = cursor.fetchall()

    conn.close()

    return leads


def update_lead_status(lead_id, status):

    conn = get_connection()
    cursor = conn.cursor()

    if status in ["Contacted", "Interested", "Negotiation"]:

        cursor.execute("""
            UPDATE leads
            SET status = ?, last_contacted = CURRENT_TIMESTAMP
            WHERE id = ?
        """, (status, lead_id))

    else:

        cursor.execute("""
            UPDATE leads
            SET status = ?
            WHERE id = ?
        """, (status, lead_id))

    conn.commit()
    conn.close()


def delete_lead(lead_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM leads WHERE id = ?",
        (lead_id,)
    )

    conn.commit()
    conn.close()

# Save generated message
def save_followup_message(lead_id, message_type, message_content):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO followup_messages
        (lead_id, message_type, message_content)
        VALUES (?, ?, ?)
    """, (lead_id, message_type, message_content))

    conn.commit()
    conn.close()


# Retrieve message history for a lead
def get_followup_history(lead_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, message_type, message_content, created_at
        FROM followup_messages
        WHERE lead_id = ?
        ORDER BY id DESC
    """, (lead_id,))

    messages = cursor.fetchall()

    conn.close()

    return messages
