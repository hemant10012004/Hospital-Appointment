import sqlite3
import csv
import os

DB_NAME = "hospital.db"

class Analytics:
    def __init__(self, db_name=DB_NAME):
        self.db_name = db_name

    def export_data(self, table_name: str, output_file: str = None) -> str:
        """Export a table to a CSV file."""
        if not output_file:
            output_file = f"{table_name}_export.csv"
            
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {table_name}")
            rows = cursor.fetchall()
            
            # Get column names
            # cursor.description is a tuple of tuples, where the first element is the column name
            headers = [description[0] for description in cursor.description]
            
            with open(output_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(headers)
                writer.writerows(rows)
            
            conn.close()
            print(f"Data from '{table_name}' exported to {os.path.abspath(output_file)}")
            return output_file
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return ""
        except IOError as e:
            print(f"File I/O error: {e}")
            return ""

    def generate_appointment_report(self):
        """Generate a joined report of appointments with patient and doctor names."""
        output_file = "full_appointment_report.csv"
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            # Complex query joining three tables
            query = """
                SELECT 
                    a.appointment_id, 
                    a.appointment_date, 
                    a.status,
                    p.name AS patient_name, 
                    p.gender AS patient_gender,
                    d.name AS doctor_name, 
                    d.specialization
                FROM appointments a
                JOIN patients p ON a.patient_id = p.patient_id
                JOIN doctors d ON a.doctor_id = d.doctor_id
                ORDER BY a.appointment_date DESC
            """
            
            cursor.execute(query)
            rows = cursor.fetchall()
            headers = [desc[0] for desc in cursor.description]
            
            with open(output_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(headers)
                writer.writerows(rows)
                
            conn.close()
            print(f"Detailed appointment report generated at {os.path.abspath(output_file)}")
        except Exception as e:
            print(f"Error generating report: {e}")
