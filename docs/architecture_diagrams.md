# Architecture & Workflow Diagrams - Smart Crop System

This document contains visual diagrams for the **Smart Crop Disease Detection & Advisory System**, covering system architecture, Git branching topology, and Docker multi-container deployment workflows.

---

## Diagram 1: System Architecture Diagram

```mermaid
graph TD
    User["👨‍🌾 Farmer / User Interface"] -->|HTTP / REST| WebUI["💻 Web Dashboard & Leaf Upload"]
    
    subgraph Flask Application Engine
        WebUI --> Controller["⚙️ Flask Routes Controller (routes.py)"]
        Controller --> Auth["🔐 Authentication & Farmer Session"]
        Controller --> AIEngine["🔬 AI Crop-Aware Classifier (disease_detection.py)"]
        Controller --> AdvisoryEngine["💊 Agronomic Treatment Advisory (advisory.py)"]
        Controller --> SensorTelemetry["🛰️ MQTT Telemetry Simulator"]
    end
    
    subgraph Data Persistence Layer
        Controller -->|SQLAlchemy ORM| DB["🗄️ PostgreSQL Database (crop_db)"]
        AIEngine -->|Store Predictions| DB
        SensorTelemetry -->|Log Readings| DB
    end
    
    subgraph Container Orchestration (Docker Compose)
        WebContainer["📦 smartcrop-web (Flask:5000)"]
        DBContainer["📦 smartcrop-db (PostgreSQL:5432)"]
        MQTTContainer["📦 smartcrop-mqtt (Mosquitto:1883)"]
        
        WebContainer -->|TCP 5432| DBContainer
        WebContainer -->|TCP 1883| MQTTContainer
    end
```

---

## Diagram 2: Git Branching Strategy & Workflow

```mermaid
gitGraph
    commit id: "e874708: chore: initialize smart crop disease project"
    branch develop
    checkout develop
    
    branch feature/authentication
    commit id: "ffc3984: feat: add farmer registration and login"
    checkout develop
    merge feature/authentication
    
    branch feature/disease-detection
    commit id: "ef32904: feat: add crop-aware disease detection module"
    checkout develop
    merge feature/disease-detection
    
    branch feature/sensor-monitoring
    commit id: "b86fb37: feat: add environmental monitoring telemetry module"
    checkout develop
    merge feature/sensor-monitoring
    
    branch feature/advisory
    commit id: "5605e1d: feat: add treatment recommendation advisory engine"
    checkout develop
    merge feature/advisory
    
    branch feature/dashboard
    commit id: "392dd8b: feat: add crop registration and analytics dashboard"
    checkout develop
    merge feature/dashboard
    
    branch feature/conflict-branch-a
    commit id: "f3c66a0: docs: update README title for Branch A"
    checkout develop
    merge feature/conflict-branch-a
    
    branch feature/conflict-branch-b
    commit id: "36b53c2: docs: update README title for Branch B"
    checkout develop
    
    checkout develop
    commit id: "c0e3e22: fix: resolve README merge conflict"
    
    checkout main
    merge develop
```

---

## Diagram 3: Docker Deployment & Containerization Workflow

```mermaid
flowchart TD
    Dev["💻 Developer Source Code"] --> Dockerfile["📄 Dockerfile (python:3.10-slim)"]
    Dev --> Compose["📄 docker-compose.yml (Web, DB, MQTT)"]
    
    Dockerfile -->|docker compose build| Image["📦 Image: smartcrop-web:latest"]
    
    Compose -->|docker compose up -d| Engine["🐳 Docker Engine Orchestrator"]
    Image --> Engine
    
    subgraph Active Container Ecosystem
        Engine --> Web["🟢 smartcrop-web (Flask Web App)"]
        Engine --> DB["🟢 smartcrop-db (PostgreSQL 15)"]
        Engine --> MQTT["🟢 smartcrop-mqtt (Mosquitto 2.0)"]
    end
    
    Web -->|Port 5000| Client["🌐 Client Browser (http://localhost:5000)"]
    DB -->|Port 5432| Volume["💾 Volume: postgres_data"]
    MQTT -->|Port 1883| Log["💾 Volume: ./data/sensor_data"]
```
