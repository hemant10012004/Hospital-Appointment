// Tab navigation
document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        const tabName = btn.getAttribute('data-tab');
        
        // Remove active class from all buttons and contents
        document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
        
        // Add active class to clicked button and corresponding content
        btn.classList.add('active');
        document.getElementById(tabName).classList.add('active');
        
        // Load data for the tab
        if (tabName === 'patients') loadPatients();
        if (tabName === 'doctors') loadDoctors();
        if (tabName === 'appointments') {
            loadAppointments();
            loadPatientOptions();
            loadDoctorOptions();
        }
    });
});

// Notification function
function showNotification(message, type = 'success') {
    const notif = document.getElementById('notification');
    notif.textContent = message;
    notif.className = `notification ${type} show`;
    setTimeout(() => {
        notif.classList.remove('show');
    }, 3000);
}

// Add Patient
document.getElementById('patientForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
        name: document.getElementById('patientName').value,
        age: document.getElementById('patientAge').value,
        gender: document.getElementById('patientGender').value,
        contact: document.getElementById('patientContact').value
    };

    try {
        const response = await fetch('/api/add-patient', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        if (response.ok) {
            showNotification(result.message, 'success');
            document.getElementById('patientForm').reset();
            loadPatients();
        } else {
            showNotification(result.message, 'error');
        }
    } catch (error) {
        showNotification('Error adding patient: ' + error.message, 'error');
    }
});

// Add Doctor
document.getElementById('doctorForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
        name: document.getElementById('doctorName').value,
        specialization: document.getElementById('doctorSpecialization').value,
        contact: document.getElementById('doctorContact').value
    };

    try {
        const response = await fetch('/api/add-doctor', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        if (response.ok) {
            showNotification(result.message, 'success');
            document.getElementById('doctorForm').reset();
            loadDoctors();
        } else {
            showNotification(result.message, 'error');
        }
    } catch (error) {
        showNotification('Error adding doctor: ' + error.message, 'error');
    }
});

// Schedule Appointment
document.getElementById('appointmentForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
        patient_id: document.getElementById('appointmentPatientId').value,
        doctor_id: document.getElementById('appointmentDoctorId').value,
        date: document.getElementById('appointmentDate').value,
        reason: document.getElementById('appointmentReason').value
    };

    try {
        const response = await fetch('/api/schedule-appointment', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        if (response.ok) {
            showNotification(result.message, 'success');
            document.getElementById('appointmentForm').reset();
            loadAppointments();
        } else {
            showNotification(result.message, 'error');
        }
    } catch (error) {
        showNotification('Error scheduling appointment: ' + error.message, 'error');
    }
});

// Load Patients
async function loadPatients() {
    try {
        const response = await fetch('/api/patients');
        const patients = await response.json();
        
        const tbody = document.querySelector('#patientTable tbody');
        tbody.innerHTML = '';
        
        patients.forEach(patient => {
            const row = tbody.insertRow();
            row.innerHTML = `
                <td>${patient.id}</td>
                <td>${patient.name}</td>
                <td>${patient.age}</td>
                <td>${patient.gender}</td>
                <td>${patient.contact}</td>
            `;
        });
    } catch (error) {
        console.error('Error loading patients:', error);
    }
}

// Load Doctors
async function loadDoctors() {
    try {
        const response = await fetch('/api/doctors');
        const doctors = await response.json();
        
        const tbody = document.querySelector('#doctorTable tbody');
        tbody.innerHTML = '';
        
        doctors.forEach(doctor => {
            const row = tbody.insertRow();
            row.innerHTML = `
                <td>${doctor.id}</td>
                <td>${doctor.name}</td>
                <td>${doctor.specialization}</td>
                <td>${doctor.contact}</td>
            `;
        });
    } catch (error) {
        console.error('Error loading doctors:', error);
    }
}

// Load Appointments
async function loadAppointments() {
    try {
        const response = await fetch('/api/appointments');
        const appointments = await response.json();
        
        const tbody = document.querySelector('#appointmentTable tbody');
        tbody.innerHTML = '';
        
        appointments.forEach(appointment => {
            const row = tbody.insertRow();
            row.innerHTML = `
                <td>${appointment.id}</td>
                <td>${appointment.patient_id}</td>
                <td>${appointment.doctor_id}</td>
                <td>${appointment.date}</td>
                <td>${appointment.reason}</td>
            `;
        });
    } catch (error) {
        console.error('Error loading appointments:', error);
    }
}

// Load Patient Options
async function loadPatientOptions() {
    try {
        const response = await fetch('/api/patients');
        const patients = await response.json();
        
        const select = document.getElementById('appointmentPatientId');
        select.innerHTML = '<option value="">Select Patient</option>';
        
        patients.forEach(patient => {
            const option = document.createElement('option');
            option.value = patient.id;
            option.textContent = `${patient.id} - ${patient.name}`;
            select.appendChild(option);
        });
    } catch (error) {
        console.error('Error loading patient options:', error);
    }
}

// Load Doctor Options
async function loadDoctorOptions() {
    try {
        const response = await fetch('/api/doctors');
        const doctors = await response.json();
        
        const select = document.getElementById('appointmentDoctorId');
        select.innerHTML = '<option value="">Select Doctor</option>';
        
        doctors.forEach(doctor => {
            const option = document.createElement('option');
            option.value = doctor.id;
            option.textContent = `${doctor.id} - ${doctor.name} (${doctor.specialization})`;
            select.appendChild(option);
        });
    } catch (error) {
        console.error('Error loading doctor options:', error);
    }
}

// Export Data
function exportData(table) {
    window.location.href = `/api/export/${table}`;
}

// Generate Report
function generateReport() {
    window.location.href = '/api/report';
}

// Initial load
loadPatients();
