# Hospital Appointment System - Web Deployment

This is a Flask-based Hospital Appointment System with a modern web interface.

## Local Deployment

```bash
pip install -r requirements.txt
python app.py
```

Visit `http://localhost:5000`

## Cloud Deployment (Render.com)

### Step 1: Create a GitHub Repository
1. Go to https://github.com/new
2. Create a new repository (e.g., `hospital-appointment`)
3. Clone it locally

### Step 2: Upload Files to GitHub
Copy these files to your GitHub repo:
- `app.py`
- `requirements.txt`
- `templates/` folder
- `static/` folder
- `data_manager.py`
- `analytics.py`
- `db_setup.py`
- `README.md`

### Step 3: Deploy on Render
1. Go to https://render.com
2. Sign up with GitHub
3. Click "New +" → "Web Service"
4. Connect your repository
5. Fill in:
   - **Name**: hospital-appointment
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
6. Click "Create Web Service"

Your app will be live in 2-3 minutes at: `https://hospital-appointment.onrender.com`

## Features
- ✅ Add/View Patients
- ✅ Add/View Doctors
- ✅ Schedule/View Appointments
- ✅ Export Reports
- ✅ Analytics Dashboard

## Note
The first deployment may take a few minutes. The free tier on Render may spin down after inactivity, which is normal.
