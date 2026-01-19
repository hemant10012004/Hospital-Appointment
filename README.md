# Hospital Appointment System

A structured hospital appointment booking system focused on efficient data handling, storage, and analysis. Built with Python, FastAPI, and SQLite.

## Features

-   **Web Interface**: Register, Login, and Book Appointments via a clean web UI.
-   **Patient & Doctor Management**: Add and view records.
-   **Appointment Scheduling**: Book appointments with automatic validation.
-   **Data Integrity**: Built on a normalized SQLite database.
-   **Analytics**: Export "clean, quarriable datasets" to CSV.

## Project Structure

-   `app.py`: The FastAPI application server.
-   `main.py`: Legacy CLI entry point.
-   `data_manager.py`: Handles all database operations (CRUD).
-   `db_setup.py`: Initializes the database and creates tables.
-   `templates/`: HTML files for the web interface.

## Getting Started

### Prerequisites

-   Python 3.x
-   Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Running the Web App (Recommended)

1.  **Start the Server**:
    ```bash
    uvicorn app:app --reload
    ```
2.  **Open Browser**:
    Go to `http://127.0.0.1:8000`

### Running the CLI (Legacy)

1.  **Start the Application**:
    ```bash
    python main.py
    ```

## Testing

To verify the system functionality:

```bash
python test_system.py
```
