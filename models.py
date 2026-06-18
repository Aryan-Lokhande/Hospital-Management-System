from flask import Flask
from flask_pymongo import PyMongo
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
mongo = PyMongo(app)

def create_collections():
    mongo.db.appointments.create_index("patient_id")
    mongo.db.bills.create_index("patient_id")
    mongo.db.inventory.create_index("item_name")
    mongo.db.patients.create_index("patient_id")
    mongo.db.staff.create_index("staff_id")

create_collections()
