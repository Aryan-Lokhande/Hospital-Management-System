from flask import Flask, jsonify, request, render_template
from flask_pymongo import PyMongo
from flask_cors import CORS
from bson import ObjectId
import os

app = Flask(__name__)
CORS(app)  

# MongoDB configuration
app.config["MONGO_URI"] = os.environ.get(
    "MONGO_URI",
    "mongodb://localhost:27017/Hospital_Database"
)
mongo = PyMongo(app)

# Render HTML pages
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/patients')
def patients():
    return render_template('patients.html')

@app.route('/appointments')
def appointments():
    return render_template('appointments.html')

@app.route('/bills')
def bills():
    return render_template('bills.html')

@app.route('/inventory')
def inventory():
    return render_template('inventory.html')

@app.route('/staff')
def staff():
    return render_template('staff.html')

#************************************************************************ Patient *****************************************************************************************************

# Improved MongoDB ObjectId validation
def get_patient_or_404(id):
    try:
        patient = mongo.db.patients.find_one({'_id': ObjectId(id)})
        if not patient:
            return None
        patient['_id'] = str(patient['_id']) 
        return patient
    except Exception as e:
        return None
    
# Route to manage patients
@app.route('/api/patients', methods=['GET', 'POST'])
def handle_patients():
    if request.method == 'POST':
        patient = request.json
        try:
            mongo.db.patients.insert_one(patient)
            return jsonify({'status': 'Patient added'}), 201
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    else:
        try:
            patients = list(mongo.db.patients.find())
            for patient in patients:
                patient['_id'] = str(patient['_id'])  # Convert ObjectId to string
            return jsonify(patients)
        except Exception as e:
            return jsonify({'error': str(e)}), 500

@app.route('/api/patients/<id>', methods=['GET', 'PUT', 'DELETE'])
def handle_patient(id):
    if request.method == 'GET':
        patient = get_patient_or_404(id)
        if patient:
            return jsonify(patient)
        else:
            return jsonify({'error': 'Patient not found'}), 404

    if request.method == 'PUT':
        updated_patient = request.json
        try:
            result = mongo.db.patients.update_one({'_id': ObjectId(id)}, {'$set': updated_patient})
            if result.matched_count:
                return jsonify({'status': 'Patient updated'}), 200
            else:
                return jsonify({'error': 'Patient not found'}), 404
        except Exception as e:
            return jsonify({'error': str(e)}), 500

    if request.method == 'DELETE':
        try:
            result = mongo.db.patients.delete_one({'_id': ObjectId(id)})
            if result.deleted_count:
                return jsonify({'status': 'Patient deleted'}), 204
            else:
                return jsonify({'error': 'Patient not found'}), 404
        except Exception as e:
            return jsonify({'error': str(e)}), 500

#************************************************************************ Appointments *****************************************************************************************************

# Fetch all appointments
@app.route('/api/appointments', methods=['GET'])
def get_appointments():
    appointments = list(mongo.db.appointments.find())
    for appointment in appointments:
        appointment['_id'] = str(appointment['_id'])  # Convert ObjectId to string for JSON response
    return jsonify(appointments)

# Fetch a specific appointment by ID
@app.route('/api/appointments/<id>', methods=['GET'])
def get_appointment(id):
    appointment = mongo.db.appointments.find_one({"_id": ObjectId(id)})
    if appointment:
        appointment['_id'] = str(appointment['_id'])  # Convert ObjectId to string for JSON response
        return jsonify(appointment)
    return jsonify({"error": "Appointment not found"}), 404

# Add a new appointment
@app.route('/api/appointments', methods=['POST'])
def add_appointment():
    new_appointment = {
        "patient_id": request.json['patient_id'],
        "doctor_id": request.json['doctor_id'],
        "date": request.json['date'],
        "time": request.json['time'],
        "reason": request.json['reason']
    }
    result = mongo.db.appointments.insert_one(new_appointment)
    return jsonify({"_id": str(result.inserted_id)}), 201

# Update an appointment
@app.route('/api/appointments/<id>', methods=['PUT'])
def update_appointment(id):
    mongo.db.appointments.update_one(
        {"_id": ObjectId(id)},
        {"$set": {
            "patient_id": request.json['patient_id'],
            "doctor_id": request.json['doctor_id'],
            "date": request.json['date'],
            "time": request.json['time'],
            "reason": request.json['reason']
        }}
    )
    return jsonify({"message": "Appointment updated successfully."})

# Delete an appointment
@app.route('/api/appointments/<id>', methods=['DELETE'])
def delete_appointment(id):
    mongo.db.appointments.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Appointment deleted successfully."})
        
#************************************************************************ Bills *****************************************************************************************************

# Route to manage bills
@app.route('/api/bills', methods=['GET', 'POST'])
def handle_bills():
    if request.method == 'POST':
        bill = request.json
        mongo.db.bills.insert_one(bill)
        return jsonify({'status': 'Bill added'}), 201
    else:
        bills = list(mongo.db.bills.find())
        for bill in bills:
            bill['_id'] = str(bill['_id'])  # Convert ObjectId to string
        return jsonify(bills)

@app.route('/api/bills/<id>', methods=['GET', 'PUT', 'DELETE'])
def handle_bill(id):
    if request.method == 'GET':
        bill = mongo.db.bills.find_one({'_id': ObjectId(id)})
        if bill:
            bill['_id'] = str(bill['_id'])  # Convert ObjectId to string
            return jsonify(bill)
        else:
            return jsonify({'error': 'Bill not found'}), 404

    if request.method == 'PUT':
        updated_bill = request.json
        result = mongo.db.bills.update_one({'_id': ObjectId(id)}, {'$set': updated_bill})
        if result.matched_count:
            return jsonify({'status': 'Bill updated'}), 200
        else:
            return jsonify({'error': 'Bill not found'}), 404

    if request.method == 'DELETE':
        result = mongo.db.bills.delete_one({'_id': ObjectId(id)})
        if result.deleted_count:
            return jsonify({'status': 'Bill deleted'}), 204
        else:
            return jsonify({'error': 'Bill not found'}), 404

#************************************************************************ Inventory *****************************************************************************************************

# Route to manage inventory
@app.route('/api/inventory', methods=['GET', 'POST'])
def handle_inventory():
    if request.method == 'POST':
        item = request.json
        mongo.db.inventory.insert_one(item)
        return jsonify({'status': 'Inventory item added'}), 201
    else:
        items = list(mongo.db.inventory.find())
        for item in items:
            item['_id'] = str(item['_id'])  # Convert ObjectId to string
        return jsonify(items)

@app.route('/api/inventory/<id>', methods=['GET', 'PUT', 'DELETE'])
def handle_inventory_item(id):
    if request.method == 'GET':
        item = mongo.db.inventory.find_one({'_id': ObjectId(id)})
        if item:
            item['_id'] = str(item['_id'])  # Convert ObjectId to string
            return jsonify(item)
        else:
            return jsonify({'error': 'Inventory item not found'}), 404

    if request.method == 'PUT':
        updated_item = request.json
        result = mongo.db.inventory.update_one({'_id': ObjectId(id)}, {'$set': updated_item})
        if result.matched_count:
            return jsonify({'status': 'Inventory item updated'}), 200
        else:
            return jsonify({'error': 'Inventory item not found'}), 404

    if request.method == 'DELETE':
        result = mongo.db.inventory.delete_one({'_id': ObjectId(id)})
        if result.deleted_count:
            return jsonify({'status': 'Inventory item deleted'}), 204
        else:
            return jsonify({'error': 'Inventory item not found'}), 404

#************************************************************************ Staff *****************************************************************************************************

# Route to manage staff
@app.route('/api/staff', methods=['GET', 'POST'])
def handle_staff():
    if request.method == 'POST':
        staff_member = request.json
        mongo.db.staff.insert_one(staff_member)
        return jsonify({'status': 'Staff member added'}), 201
    else:
        staff = list(mongo.db.staff.find())
        for member in staff:
            member['_id'] = str(member['_id'])  # Convert ObjectId to string
        return jsonify(staff)

@app.route('/api/staff/<id>', methods=['GET', 'PUT', 'DELETE'])
def handle_staff_member(id):
    if request.method == 'GET':
        staff_member = mongo.db.staff.find_one({'_id': ObjectId(id)})
        if staff_member:
            staff_member['_id'] = str(staff_member['_id'])  # Convert ObjectId to string
            return jsonify(staff_member)
        else:
            return jsonify({'error': 'Staff member not found'}), 404

    if request.method == 'PUT':
        updated_member = request.json
        result = mongo.db.staff.update_one({'_id': ObjectId(id)}, {'$set': updated_member})
        if result.matched_count:
            return jsonify({'status': 'Staff member updated'}), 200
        else:
            return jsonify({'error': 'Staff member not found'}), 404

    if request.method == 'DELETE':
        result = mongo.db.staff.delete_one({'_id': ObjectId(id)})
        if result.deleted_count:
            return jsonify({'status': 'Staff member deleted'}), 204
        else:
            return jsonify({'error': 'Staff member not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)
