from fastapi import FastAPI, Request, Form, Depends, HTTPException, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from data_manager import DataManager
import hashlib
import sqlite3

app = FastAPI()
# We would mount static files here if we had CSS/JS
# app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

dm = DataManager()

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def verify_user(email, password):
    conn = dm._get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT patient_id, name, password FROM patients WHERE email = ?", (email,))
    user = cursor.fetchone()
    conn.close()
    
    if user:
        if user[2] == hash_password(password):
            return user
    return None

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@app.post("/register")
async def register(request: Request, name: str = Form(...), age: int = Form(...), 
                  gender: str = Form(...), contact: str = Form(...), 
                  email: str = Form(...), password: str = Form(...)):
    
    hashed = hash_password(password)
    
    conn = dm._get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO patients (name, age, gender, contact, email, password)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, age, gender, contact, email, hashed))
        conn.commit()
    except sqlite3.IntegrityError:
        return templates.TemplateResponse("register.html", {"request": request, "error": "Email already registered."})
    finally:
        conn.close()
        
    return RedirectResponse(url="/login", status_code=303)

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
async def login(request: Request, email: str = Form(...), password: str = Form(...)):
    user = verify_user(email, password)
    if not user:
        return templates.TemplateResponse("login.html", {"request": request, "error": "Invalid credentials"})
    
    # In a real app, use SessionMiddleware or JWT. For simplicity, we'll pass ID in URL (NOT SECURE for production)
    # or just set a cookie manually. Let's use a specialized Redirect with cookie.
    response = RedirectResponse(url="/dashboard", status_code=303)
    response.set_cookie(key="user_id", value=str(user[0]))
    response.set_cookie(key="user_name", value=user[1])
    return response

@app.get("/logout")
async def logout(request: Request):
    response = RedirectResponse(url="/", status_code=303)
    response.delete_cookie("user_id")
    response.delete_cookie("user_name")
    return response

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    user_id = request.cookies.get("user_id")
    user_name = request.cookies.get("user_name")
    
    if not user_id:
        return RedirectResponse(url="/login")
        
    doctors = dm.get_doctors()
    
    # Get my appointments
    conn = dm._get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT a.appointment_date, a.status, d.name, d.specialization 
        FROM appointments a
        JOIN doctors d ON a.doctor_id = d.doctor_id
        WHERE a.patient_id = ?
    """, (user_id,))
    my_appointments = cursor.fetchall()
    conn.close()
    
    return templates.TemplateResponse("dashboard.html", {
        "request": request, 
        "user_name": user_name,
        "doctors": doctors,
        "appointments": my_appointments
    })

@app.post("/book")
async def book_appointment(request: Request, doctor_id: int = Form(...), date: str = Form(...), reason: str = Form(...)):
    user_id = request.cookies.get("user_id")
    if not user_id:
        return RedirectResponse(url="/login", status_code=303)
        
    dm.schedule_appointment(int(user_id), doctor_id, date, reason)
    return RedirectResponse(url="/dashboard", status_code=303)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
