import sqlite3

DB_NAME = "hospital.db"

def migrate_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    try:
        # Add email column
        cursor.execute("ALTER TABLE patients ADD COLUMN email TEXT")
        print("Added 'email' column.")
    except sqlite3.OperationalError as e:
        print(f"Skipping email addition: {e}")

    try:
        # Add password column
        cursor.execute("ALTER TABLE patients ADD COLUMN password TEXT")
        print("Added 'password' column.")
    except sqlite3.OperationalError as e:
        print(f"Skipping password addition: {e}")

    conn.commit()
    conn.close()

if __name__ == "__main__":
    migrate_db()
