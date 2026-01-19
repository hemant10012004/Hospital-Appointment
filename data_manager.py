import sqlite3
from typing import List, Tuple, Optional

DB_NAME = "hospital.db"

class DataManager:
    def __init__(self, db_name=DB_NAME):
        self.db_name = db_name

    def _get_connection(self):
        try:
            conn = sqlite3.connect(self.db_name)
            conn.execute("PRAGMA foreign_keys = ON") # Ensure foreign key constraints are enforced
            return conn
        except sqlite3.Error as e:
            print(f"Database connection error: {e}")
            return None

    def add_patient(self, name: str, age: int, gender: str, contact: str) -> bool:
        conn = self._get_connection()
        if not conn:
            return False
        try:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO patients (name, age, gender, contact)
                VALUES (?, ?, ?, ?)
            """, (name, age, gender, contact))
            conn.commit()
            print(f"Patient '{name}' added successfully.")
            return True
        except sqlite3.IntegrityError as e:
            print(f"Error adding patient: {e}")
            return False
        finally:
            conn.close()

    def add_doctor(self, name: str, specialization: str, contact: str) -> bool:
        conn = self._get_connection()
        if not conn:
            return False
        try:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO doctors (name, specialization, contact)
                VALUES (?, ?, ?)
            """, (name, specialization, contact))
            conn.commit()
            print(f"Doctor '{name}' added successfully.")
            return True
        except sqlite3.Error as e:
            print(f"Error adding doctor: {e}")
            return False
        finally:
            conn.close()

    def schedule_appointment(self, patient_id: int, doctor_id: int, date: str, reason: str) -> bool:
        conn = self._get_connection()
        if not conn:
            return False
        try:
            cursor = conn.cursor()
            # Check if doctor and patient exist is handled by Foreign Key constraints,
            # but we can try inserting directly.
            cursor.execute("""
                INSERT INTO appointments (patient_id, doctor_id, appointment_date, reason)
                VALUES (?, ?, ?, ?)
            """, (patient_id, doctor_id, date, reason))
            conn.commit()
            print("Appointment scheduled successfully.")
            return True
        except sqlite3.IntegrityError as e:
            print(f"Error scheduling appointment (Check ID validity): {e}")
            return False
        finally:
            conn.close()

    def get_patients(self) -> List[Tuple]:
        conn = self._get_connection()
        if not conn:
            return []
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM patients")
            return cursor.fetchall()
        finally:
            conn.close()

    def get_doctors(self) -> List[Tuple]:
        conn = self._get_connection()
        if not conn:
            return []
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM doctors")
            return cursor.fetchall()
        finally:
            conn.close()
            
    def get_appointments(self) -> List[Tuple]:
        conn = self._get_connection()
        if not conn:
            return []
        try:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT a.appointment_id, p.name, d.name, a.appointment_date, a.status 
                FROM appointments a
                JOIN patients p ON a.patient_id = p.patient_id
                JOIN doctors d ON a.doctor_id = d.doctor_id
            """)
            return cursor.fetchall()
        finally:
            conn.close()
