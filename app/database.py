from datetime import datetime
from app import db

class Farmer(db.Model):
    __tablename__ = 'farmers'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=True)
    password_hash = db.Column(db.String(200), nullable=False)
    farm_name = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    crops = db.relationship('Crop', backref='farmer', lazy=True)
    records = db.relationship('DetectionRecord', backref='farmer', lazy=True)

class Crop(db.Model):
    __tablename__ = 'crops'
    
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey('farmers.id'), nullable=False)
    crop_name = db.Column(db.String(100), nullable=False)
    crop_variety = db.Column(db.String(100), nullable=True, default="Standard Hybrid")
    crop_type = db.Column(db.String(50), nullable=False)
    farm_name = db.Column(db.String(100), nullable=False)
    planting_date = db.Column(db.String(30), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    soil_irrigation = db.Column(db.String(100), nullable=True, default="Loam Soil - Drip Irrigation")
    field_area = db.Column(db.String(50), nullable=True, default="2.5 Acres")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class DetectionRecord(db.Model):
    __tablename__ = 'detection_records'
    
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey('farmers.id'), nullable=True)
    crop_name = db.Column(db.String(100), nullable=False)
    image_path = db.Column(db.String(255), nullable=False)
    disease_detected = db.Column(db.String(100), nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    severity = db.Column(db.String(50), default="Moderate")
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class SensorData(db.Model):
    __tablename__ = 'sensor_data'
    
    id = db.Column(db.Integer, primary_key=True)
    temperature = db.Column(db.Float, nullable=False)
    humidity = db.Column(db.Float, nullable=False)
    soil_moisture = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), default="Normal")
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
