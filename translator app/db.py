import sqlite3


def create_database():

    conn = sqlite3.connect("translations.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_text TEXT,
            translated_text TEXT,
            source_lang TEXT,
            target_lang TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()



def save_translation(
        source_text,
        translated_text,
        source_lang,
        target_lang):

    conn = sqlite3.connect("translations.db")

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO history(
            source_text,
            translated_text,
            source_lang,
            target_lang
        )
        VALUES (?, ?, ?, ?)
    """,
    (
        source_text,
        translated_text,
        source_lang,
        target_lang
    ))

    conn.commit()
    conn.close()



def get_history():

    conn = sqlite3.connect("translations.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM history
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows