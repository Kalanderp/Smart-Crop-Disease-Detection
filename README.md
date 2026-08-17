# Smart Crop Disease Detection & Advisory System 🌾🛡️

An intelligent agricultural monitoring platform designed for small and enterprise farmers. The system enables farmer registration, crop track management, computer vision leaf disease diagnosis, AI-driven treatment advisory, and real-time environmental monitoring (MQTT sensor simulator).

---

## 📁 Project Architecture & Components

```text
Smart-Crop-Disease-System/
├── app/
│   ├── __init__.py          # Flask application factory & setup
│   ├── routes.py            # HTTP route definitions & controllers
│   ├── disease_detection.py # Computer vision disease classifier engine
│   ├── advisory.py          # Agronomic treatment recommendation system
│   ├── database.py          # SQLAlchemy models (Farmer, Crop, Record, Sensor)
│   ├── templates/           # HTML Jinja2 templates (index, dashboard, result)
│   └── static/              # Sleek glassmorphism CSS & interactive JS scripts
├── models/
│   └── disease_model/       # Trained ML/DL model binary files
├── data/
│   ├── sample_images/       # Sample crop leaf test dataset
│   └── sensor_data/         # Simulated IoT MQTT sensor logs
├── tests/                   # Automated unit & integration tests
├── docs/                    # Diagrams, architecture flow, and execution screenshots
├── requirements.txt         # Dependencies list
├── Dockerfile               # Container builder
├── docker-compose.yml       # Multi-service container orchestration
├── .env.example             # Environment template configuration
└── run.py                   # Main Flask launcher entry point
```

---

## ⚡ Quick Start (Local Execution)

### 1. Prerequisites & Repository Clone
- Python 3.10 or higher installed.

```bash
git clone https://github.com/Kalanderp/Smart-Crop-Disease-Detection.git
cd Smart-Crop-Disease-Detection
```

### 2. Setup Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate   # On Windows
# source venv/bin/activate # On Linux/macOS
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python run.py
```
Open [http://localhost:5000](http://localhost:5000) in your browser.

---

## 🐳 Docker Deployment

### Run with Docker Compose (Flask + PostgreSQL)
```bash
docker-compose up --build
```
Access the service at [http://localhost:5000](http://localhost:5000).

---

## 🧪 Testing

Run unit tests with pytest:
```bash
pytest tests/
```
