# Hospital Appointment System

A structured hospital appointment booking system focused on efficient data handling, storage, and analysis. Built with Python and SQLite, it emphasizes relational database design and data integrity.

## Features

-   **Patient & Doctor Management**: Add and view records for patients and doctors.
-   **Appointment Scheduling**: Book appointments with automatic validation (Foreign Key constraints).
-   **Data Integrity**: Built on a normalized SQLite database.
-   **Analytics**: Export "clean, quarriable datasets" to CSV for analysis.
-   **CLI Interface**: Simple, menu-driven command-line interface.

## Project Structure

-   `main.py`: The main entry point for the application. Contains the CLI menu.
-   `data_manager.py`: Handles all database operations (CRUD).
-   `setup_db.py`: Initializes the database and creates tables.
-   `analytics.py`: Generates reports and exports data to CSV.
-   `hospital.db`: The SQLite database file (created automatically).

## Getting Started

### Prerequisites

-   Python 3.x installed.

### Installation & Setup

1.  **Clone/Download** the repository to your local machine.
2.  **Initialize the Database**:
    Run the setup script to create the database tables.
    ```bash
    python db_setup.py
    ```

### Usage

1.  **Run the Application**:
    ```bash
    python main.py
    ```
2.  **Navigate the Menu**:
    -   Use options `1-2` to register Patients and Doctors.
    -   Use option `3` to book an Appointment (requires Patient ID and Doctor ID).
    -   Use option `7` to generate CSV reports.

## Testing

To verify the system functionality and constraints:

```bash
python test_system.py
```

## Analytics

Reports are generated in the project directory as CSV files:
-   `patients_export.csv`
-   `doctors_export.csv`
-   `full_appointment_report.csv`
