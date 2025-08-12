# db.py
import mysql.connector
from config import MYSQL_CONFIG

def get_connection():
    """Create a connection to the MySQL database."""
    return mysql.connector.connect(**MYSQL_CONFIG)

def get_contacts(limit=10):
    """Fetch a list of contacts from the Contacts table."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT contact_id, first_name, last_name, email
        FROM Contacts
        ORDER BY created_at ASC
        LIMIT %s
    """, (limit,))
    results = cursor.fetchall()
    conn.close()
    return results

def get_template(template_name):
    """Fetch an email template by name."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT template_id, subject_template, body_template
        FROM EmailTemplates
        WHERE template_name = %s
    """, (template_name,))
    result = cursor.fetchone()
    conn.close()
    return result

def log_email(contact_id, template_id, status='SENT', parent_log_id=None, follow_up_date=None):
    """Insert a record into EmailLog after sending."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO EmailLog (contact_id, template_id, status, parent_log_id, follow_up_due_at)
        VALUES (%s, %s, %s, %s, %s)
    """, (contact_id, template_id, status, parent_log_id, follow_up_date))
    conn.commit()
    conn.close()
