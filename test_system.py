import os
import unittest
from data_manager import DataManager
from analytics import Analytics
import sqlite3

# Use a separate DB for testing
TEST_DB = "test_hospital.db"

class TestHospitalSystem(unittest.TestCase):
    def setUp(self):
        # Remove test db if exists
        if os.path.exists(TEST_DB):
            os.remove(TEST_DB)
        
        # Setup tables manually or by calling db_setup functions if they were refactored.
        # Here I'll just rely on DataManager to handle connection but I need to create tables first.
        # Since DataManager doesn't create tables, I need to do it here or import db_setup.
        import db_setup
        self.conn = sqlite3.connect(TEST_DB)
        db_setup.create_tables(self.conn)
        self.conn.close()
        
        self.dm = DataManager(db_name=TEST_DB)
        self.analytics = Analytics(db_name=TEST_DB)

    def tearDown(self):
        if os.path.exists(TEST_DB):
            try:
                os.remove(TEST_DB)
            except PermissionError:
                pass # Windows might hold the file lock

    def test_add_patient(self):
        success = self.dm.add_patient("John Doe", 30, "Male", "555-0100")
        self.assertTrue(success)
        patients = self.dm.get_patients()
        self.assertEqual(len(patients), 1)
        self.assertEqual(patients[0][1], "John Doe")

    def test_add_doctor(self):
        success = self.dm.add_doctor("Dr. Smith", "Cardiology", "555-0200")
        self.assertTrue(success)
        doctors = self.dm.get_doctors()
        self.assertEqual(len(doctors), 1)
        self.assertEqual(doctors[0][1], "Dr. Smith")

    def test_schedule_appointment(self):
        self.dm.add_patient("Jane Doe", 25, "Female", "555-0101")
        self.dm.add_doctor("Dr. House", "Diagnostics", "555-0201")
        
        # Get IDs (assuming auto-increment starts at 1)
        p_id = 1
        d_id = 1
        
        success = self.dm.schedule_appointment(p_id, d_id, "2023-10-27", "Checkup")
        self.assertTrue(success)
        
        apps = self.dm.get_appointments()
        self.assertEqual(len(apps), 1)
        self.assertEqual(apps[0][1], "Jane Doe")
        self.assertEqual(apps[0][2], "Dr. House")

    def test_foreign_key_constraint(self):
        # Try to book for non-existent doctor/patient
        success = self.dm.schedule_appointment(999, 999, "2023-10-27", "Fail")
        self.assertFalse(success)

    def test_analytics_export(self):
        self.dm.add_patient("Alice", 40, "F", "555-0300")
        self.analytics.export_data("patients", "test_patients.csv")
        self.assertTrue(os.path.exists("test_patients.csv"))
        import csv
        with open("test_patients.csv", 'r') as f:
            reader = csv.reader(f)
            rows = list(reader)
            self.assertGreater(len(rows), 1) # Header + data
        
        if os.path.exists("test_patients.csv"):
            os.remove("test_patients.csv")

if __name__ == '__main__':
    unittest.main()
