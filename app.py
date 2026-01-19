from flask import Flask, render_template, request, jsonify, send_file
from data_manager import DataManager
from analytics import Analytics
import json

app = Flask(__name__)
dm = DataManager()
analytics = Analytics()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/add-patient', methods=['POST'])
def add_patient():
    try:
        data = request.json
        result = dm.add_patient(data['name'], int(data['age']), data['gender'], data['contact'])
        if result:
            return jsonify({'status': 'success', 'message': 'Patient added successfully'})
        else:
            return jsonify({'status': 'error', 'message': 'Failed to add patient'}), 400
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/add-doctor', methods=['POST'])
def add_doctor():
    try:
        data = request.json
        result = dm.add_doctor(data['name'], data['specialization'], data['contact'])
        if result:
            return jsonify({'status': 'success', 'message': 'Doctor added successfully'})
        else:
            return jsonify({'status': 'error', 'message': 'Failed to add doctor'}), 400
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/schedule-appointment', methods=['POST'])
def schedule_appointment():
    try:
        data = request.json
        result = dm.schedule_appointment(int(data['patient_id']), int(data['doctor_id']), data['date'], data['reason'])
        if result:
            return jsonify({'status': 'success', 'message': 'Appointment scheduled successfully'})
        else:
            return jsonify({'status': 'error', 'message': 'Failed to schedule appointment'}), 400
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/patients', methods=['GET'])
def get_patients():
    try:
        patients = dm.get_patients()
        patient_list = []
        for p in patients:
            patient_list.append({
                'id': p[0],
                'name': p[1],
                'age': p[2],
                'gender': p[3],
                'contact': p[4]
            })
        return jsonify(patient_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/doctors', methods=['GET'])
def get_doctors():
    try:
        doctors = dm.get_doctors()
        doctor_list = []
        for d in doctors:
            doctor_list.append({
                'id': d[0],
                'name': d[1],
                'specialization': d[2],
                'contact': d[3]
            })
        return jsonify(doctor_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/appointments', methods=['GET'])
def get_appointments():
    try:
        appointments = dm.get_appointments()
        appointment_list = []
        for a in appointments:
            appointment_list.append({
                'id': a[0],
                'patient_id': a[1],
                'doctor_id': a[2],
                'date': a[3],
                'reason': a[4]
            })
        return jsonify(appointment_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/export/<table>', methods=['GET'])
def export_data(table):
    try:
        file_path = analytics.export_data(table)
        if file_path:
            return send_file(file_path, as_attachment=True)
        else:
            return jsonify({'error': 'Export failed'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/report', methods=['GET'])
def get_report():
    try:
        file_path = analytics.generate_appointment_report()
        if file_path:
            return send_file(file_path, as_attachment=True)
        else:
            return jsonify({'error': 'Report generation failed'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
