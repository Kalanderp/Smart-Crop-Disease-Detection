import os
from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify, current_app
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash

from app import db
from app.database import Farmer, Crop, DetectionRecord, SensorData
from app.disease_detection import detect_disease
from app.advisory import get_advisory

bp = Blueprint('main', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_current_sensor_data():
    """Returns real-time or simulated MQTT sensor readings."""
    latest = SensorData.query.order_by(SensorData.timestamp.desc()).first()
    if not latest:
        latest = SensorData(
            temperature=29.0,
            humidity=72.0,
            soil_moisture=48.0,
            status="Normal",
            timestamp=datetime.utcnow()
        )
        db.session.add(latest)
        db.session.commit()
    return latest

@bp.route('/')
def index():
    if 'farmer_id' in session:
        return redirect(url_for('main.dashboard'))
    return render_template('index.html')

@bp.route('/register', methods=['POST'])
def register():
    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    password = request.form.get('password')
    farm_name = request.form.get('farm_name')

    if not email or not password or not name:
        flash('Please fill in all required fields.', 'danger')
        return redirect(url_for('main.index'))

    existing_farmer = Farmer.query.filter_by(email=email).first()
    if existing_farmer:
        flash('Email address already registered. Please login.', 'warning')
        return redirect(url_for('main.index'))

    new_farmer = Farmer(
        name=name,
        email=email,
        phone=phone,
        password_hash=generate_password_hash(password),
        farm_name=farm_name or "Green Valley Farm"
    )
    db.session.add(new_farmer)
    db.session.commit()

    # Pre-populate sample crops for demonstration (7 fields input per crop)
    sample_crops = [
        Crop(farmer_id=new_farmer.id, crop_name="Tomato", crop_variety="Arka Vikas", crop_type="Solanaceae", farm_name=new_farmer.farm_name, planting_date="2026-08-01", location="North Plot A", soil_irrigation="Clay Loam - Drip", field_area="2.5 Acres"),
        Crop(farmer_id=new_farmer.id, crop_name="Corn (Maize)", crop_variety="Hybrid HQPM-1", crop_type="Poaceae", farm_name=new_farmer.farm_name, planting_date="2026-07-15", location="East Plot B", soil_irrigation="Sandy Loam - Furrow", field_area="5.0 Acres"),
        Crop(farmer_id=new_farmer.id, crop_name="Wheat", crop_variety="HD-2967", crop_type="Poaceae", farm_name=new_farmer.farm_name, planting_date="2026-06-10", location="South Field C", soil_irrigation="Alluvial Soil - Sprinkler", field_area="4.0 Acres"),
        Crop(farmer_id=new_farmer.id, crop_name="Cotton", crop_variety="Bt Cotton II", crop_type="Malvaceae", farm_name=new_farmer.farm_name, planting_date="2026-05-20", location="West Plot D", soil_irrigation="Black Soil - Drip", field_area="3.5 Acres"),
        Crop(farmer_id=new_farmer.id, crop_name="Apple", crop_variety="Royal Gala", crop_type="Rosaceae", farm_name=new_farmer.farm_name, planting_date="2026-03-01", location="Orchard Plot 1", soil_irrigation="Loamy Soil - Micro-Sprinkler", field_area="6.0 Acres"),
        Crop(farmer_id=new_farmer.id, crop_name="Rice (Paddy)", crop_variety="Basmati 1121", crop_type="Poaceae", farm_name=new_farmer.farm_name, planting_date="2026-07-01", location="Lower Basin E", soil_irrigation="Clay Soil - Flood Basin", field_area="8.0 Acres"),
        Crop(farmer_id=new_farmer.id, crop_name="Potato", crop_variety="Kufri Jyoti", crop_type="Solanaceae", farm_name=new_farmer.farm_name, planting_date="2026-08-05", location="Central Plot F", soil_irrigation="Sandy Soil - Drip", field_area="2.0 Acres")
    ]
    db.session.add_all(sample_crops)
    db.session.commit()

    session['farmer_id'] = new_farmer.id
    session['farmer_name'] = new_farmer.name
    session['farm_name'] = new_farmer.farm_name

    flash('Registration successful! Welcome to Smart Crop System.', 'success')
    return redirect(url_for('main.dashboard'))

@bp.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')

    farmer = Farmer.query.filter_by(email=email).first()
    if farmer and check_password_hash(farmer.password_hash, password):
        session['farmer_id'] = farmer.id
        session['farmer_name'] = farmer.name
        session['farm_name'] = farmer.farm_name
        flash(f'Welcome back, {farmer.name}!', 'success')
        return redirect(url_for('main.dashboard'))
    
    # Demo bypass for testing
    if email == "farmer@smartcrop.com" and password == "demo123":
        demo_farmer = Farmer.query.filter_by(email="farmer@smartcrop.com").first()
        if not demo_farmer:
            demo_farmer = Farmer(
                name="John Doe",
                email="farmer@smartcrop.com",
                phone="+1-555-0199",
                password_hash=generate_password_hash("demo123"),
                farm_name="Green Valley Farm"
            )
            db.session.add(demo_farmer)
            db.session.commit()
            
            # Pre-populate 7 crop fields
            demo_crops = [
                Crop(farmer_id=demo_farmer.id, crop_name="Tomato", crop_variety="Arka Vikas", crop_type="Solanaceae", farm_name="Green Valley Farm", planting_date="2026-08-01", location="North Field A", soil_irrigation="Clay Loam - Drip", field_area="2.5 Acres"),
                Crop(farmer_id=demo_farmer.id, crop_name="Corn (Maize)", crop_variety="Hybrid HQPM-1", crop_type="Poaceae", farm_name="Green Valley Farm", planting_date="2026-07-15", location="East Field B", soil_irrigation="Sandy Loam - Furrow", field_area="5.0 Acres"),
                Crop(farmer_id=demo_farmer.id, crop_name="Wheat", crop_variety="HD-2967", crop_type="Poaceae", farm_name="Green Valley Farm", planting_date="2026-06-10", location="South Field C", soil_irrigation="Alluvial Soil - Sprinkler", field_area="4.0 Acres"),
                Crop(farmer_id=demo_farmer.id, crop_name="Cotton", crop_variety="Bt Cotton II", crop_type="Malvaceae", farm_name="Green Valley Farm", planting_date="2026-05-20", location="West Field D", soil_irrigation="Black Soil - Drip", field_area="3.5 Acres"),
                Crop(farmer_id=demo_farmer.id, crop_name="Apple", crop_variety="Royal Gala", crop_type="Rosaceae", farm_name="Green Valley Farm", planting_date="2026-03-01", location="Orchard Plot 1", soil_irrigation="Loamy Soil - Micro-Sprinkler", field_area="6.0 Acres"),
                Crop(farmer_id=demo_farmer.id, crop_name="Rice (Paddy)", crop_variety="Basmati 1121", crop_type="Poaceae", farm_name="Green Valley Farm", planting_date="2026-07-01", location="Lower Basin E", soil_irrigation="Clay Soil - Flood Basin", field_area="8.0 Acres"),
                Crop(farmer_id=demo_farmer.id, crop_name="Potato", crop_variety="Kufri Jyoti", crop_type="Solanaceae", farm_name="Green Valley Farm", planting_date="2026-08-05", location="Central Plot F", soil_irrigation="Sandy Soil - Drip", field_area="2.0 Acres")
            ]
            db.session.add_all(demo_crops)
            db.session.commit()

        session['farmer_id'] = demo_farmer.id
        session['farmer_name'] = demo_farmer.name
        session['farm_name'] = demo_farmer.farm_name
        return redirect(url_for('main.dashboard'))

    flash('Invalid email or password.', 'danger')
    return redirect(url_for('main.index'))

@bp.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully.', 'info')
    return redirect(url_for('main.index'))

@bp.route('/dashboard')
def dashboard():
    farmer_id = session.get('farmer_id')
    farmer_name = session.get('farmer_name', 'Guest Farmer')
    farm_name = session.get('farm_name', 'Green Valley Farm')

    crops = Crop.query.filter_by(farmer_id=farmer_id).all() if farmer_id else []
    records = DetectionRecord.query.filter_by(farmer_id=farmer_id).order_by(DetectionRecord.timestamp.desc()).all() if farmer_id else []

    total_farms = 1 if farmer_id else 0
    total_crops = len(crops)
    detected_diseases = len([r for r in records if "Healthy" not in r.disease_detected])
    healthy_crops = len([r for r in records if "Healthy" in r.disease_detected])

    sensors = get_current_sensor_data()

    return render_template(
        'dashboard.html',
        farmer_name=farmer_name,
        farm_name=farm_name,
        total_farms=total_farms,
        total_crops=total_crops,
        detected_diseases=detected_diseases,
        healthy_crops=healthy_crops,
        sensors=sensors,
        crops=crops,
        records=records
    )

@bp.route('/crop/add', methods=['POST'])
def add_crop():
    if 'farmer_id' not in session:
        flash('Please login to add crops.', 'warning')
        return redirect(url_for('main.index'))

    crop_name = request.form.get('crop_name')
    crop_variety = request.form.get('crop_variety', 'Standard Hybrid')
    crop_type = request.form.get('crop_type')
    farm_name = request.form.get('farm_name', session.get('farm_name', 'Green Valley Farm'))
    planting_date = request.form.get('planting_date')
    location = request.form.get('location', 'Main Field')
    soil_irrigation = request.form.get('soil_irrigation', 'Loam Soil - Drip Irrigation')
    field_area = request.form.get('field_area', '2.5 Acres')

    if not crop_name or not crop_type or not planting_date:
        flash('Please fill in all required crop details.', 'danger')
        return redirect(url_for('main.dashboard'))

    new_crop = Crop(
        farmer_id=session['farmer_id'],
        crop_name=crop_name,
        crop_variety=crop_variety,
        crop_type=crop_type,
        farm_name=farm_name,
        planting_date=planting_date,
        location=location,
        soil_irrigation=soil_irrigation,
        field_area=field_area
    )
    db.session.add(new_crop)
    db.session.commit()

    flash(f'Crop plot "{crop_name} ({crop_variety})" registered successfully!', 'success')
    return redirect(url_for('main.dashboard'))

@bp.route('/upload', methods=['POST'])
def upload_image():
    if 'file' not in request.files:
        flash('No image file selected.', 'danger')
        return redirect(url_for('main.dashboard'))

    file = request.files['file']
    crop_name = request.form.get('crop_name', 'Tomato')

    if file.filename == '':
        flash('No file selected for uploading.', 'danger')
        return redirect(url_for('main.dashboard'))

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        timestamp_prefix = datetime.now().strftime('%Y%m%d_%H%M%S_')
        unique_filename = timestamp_prefix + filename
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(file_path)

        rel_path = f"uploads/{unique_filename}"
        detection_res = detect_disease(file_path, crop_name=crop_name)

        farmer_id = session.get('farmer_id')

        record = DetectionRecord(
            farmer_id=farmer_id,
            crop_name=crop_name,
            image_path=rel_path,
            disease_detected=detection_res['disease'],
            confidence=detection_res['confidence'],
            severity=detection_res.get('severity', 'Moderate')
        )
        db.session.add(record)
        db.session.commit()

        return redirect(url_for('main.result', record_id=record.id))
    else:
        flash('Allowed image types: PNG, JPG, JPEG, WEBP', 'danger')
        return redirect(url_for('main.dashboard'))

@bp.route('/result/<int:record_id>')
def result(record_id):
    record = DetectionRecord.query.get_or_404(record_id)
    advisory_info = get_advisory(record.disease_detected)
    sensors = get_current_sensor_data()

    return render_template(
        'result.html',
        record=record,
        advisory=advisory_info,
        sensors=sensors
    )

@bp.route('/api/sensors')
def api_sensors():
    sensors = get_current_sensor_data()
    return jsonify({
        "temperature": sensors.temperature,
        "humidity": sensors.humidity,
        "soil_moisture": sensors.soil_moisture,
        "status": sensors.status,
        "timestamp": sensors.timestamp.strftime('%Y-%m-%d %H:%M:%S')
    })
