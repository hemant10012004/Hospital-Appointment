import sys
from data_manager import DataManager
from analytics import Analytics

def print_menu():
    print("\n--- Hospital Appointment System ---")
    print("1. Add New Patient")
    print("2. Add New Doctor")
    print("3. Schedule Appointment")
    print("4. View All Patients")
    print("5. View All Doctors")
    print("6. View All Appointments")
    print("7. Generate Analytics Reports")
    print("8. Exit")

def main():
    dm = DataManager()
    analytics = Analytics()

    while True:
        print_menu()
        choice = input("Enter your choice (1-8): ")

        if choice == '1':
            name = input("Enter Patient Name: ")
            try:
                age = int(input("Enter Age: "))
            except ValueError:
                print("Invalid age. Please enter a number.")
                continue
            gender = input("Enter Gender: ")
            contact = input("Enter Contact Info: ")
            dm.add_patient(name, age, gender, contact)

        elif choice == '2':
            name = input("Enter Doctor Name: ")
            spec = input("Enter Specialization: ")
            contact = input("Enter Contact Info: ")
            dm.add_doctor(name, spec, contact)

        elif choice == '3':
            # Simplified flow: user inputs IDs directly. 
            # In a real app, you'd list patients/doctors first.
            try:
                p_id = int(input("Enter Patient ID: "))
                d_id = int(input("Enter Doctor ID: "))
                date = input("Enter Date (YYYY-MM-DD): ")
                reason = input("Enter Reason: ")
                dm.schedule_appointment(p_id, d_id, date, reason)
            except ValueError:
                print("Invalid input. IDs must be numbers.")

        elif choice == '4':
            patients = dm.get_patients()
            print("\n--- Patients List ---")
            for p in patients:
                print(p)

        elif choice == '5':
            doctors = dm.get_doctors()
            print("\n--- Doctors List ---")
            for d in doctors:
                print(d)
        
        elif choice == '6':
            apps = dm.get_appointments()
            print("\n--- Appointments List ---")
            for a in apps:
                print(a)

        elif choice == '7':
            print("Generating reports...")
            analytics.export_data("patients")
            analytics.export_data("doctors")
            analytics.generate_appointment_report()
            print("Done.")

        elif choice == '8':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
