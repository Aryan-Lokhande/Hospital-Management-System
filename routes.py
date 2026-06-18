from flask import Flask, jsonify, request
from models import mongo

app = Flask(__name__)

# Route to handle patients
@app.route('/api/patients', methods=['GET', 'POST'])
def handle_patients():
    if request.method == 'POST':
        patient = request.json
        mongo.db.patients.insert_one(patient)
        return jsonify({'status': 'Patient added'}), 201
    else:
        patients = list(mongo.db.patients.find())
        return jsonify(patients)

# Route to handle appointments
@app.route('/api/appointments', methods=['GET', 'POST'])
def handle_appointments():
    if request.method == 'POST':
        appointment = request.json
        mongo.db.appointments.insert_one(appointment)
        return jsonify({'status': 'Appointment added'}), 201
    else:
        appointments = list(mongo.db.appointments.find())
        return jsonify(appointments)

# Route to handle bills
@app.route('/api/bills', methods=['GET', 'POST'])
def handle_bills():
    if request.method == 'POST':
        bill = request.json
        mongo.db.bills.insert_one(bill)
        return jsonify({'status': 'Bill added'}), 201
    else:
        bills = list(mongo.db.bills.find())
        return jsonify(bills)

# Route to handle inventory
@app.route('/api/inventory', methods=['GET', 'POST'])
def handle_inventory():
    if request.method == 'POST':
        item = request.json
        mongo.db.inventory.insert_one(item)
        return jsonify({'status': 'Item added'}), 201
    else:
        items = list(mongo.db.inventory.find())
        return jsonify(items)

# Route to handle staff
@app.route('/api/staff', methods=['GET', 'POST'])
def handle_staff():
    if request.method == 'POST':
        staff_member = request.json
        mongo.db.staff.insert_one(staff_member)
        return jsonify({'status': 'Staff member added'}), 201
    else:
        staff = list(mongo.db.staff.find())
        return jsonify(staff)

if __name__ == '__main__':
    app.run(debug=True)
