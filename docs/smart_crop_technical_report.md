# GIT & DOCKER TECHNICAL ASSIGNMENT
## Comprehensive Project Report & Implementation Analysis
### Smart Crop Disease Detection & Advisory System

---

## PAGE 1 — Title Page & Project Metadata

```text
===================================================================================
                   GIT & DOCKER TECHNICAL ASSIGNMENT
                                 REPORT
===================================================================================

PROJECT TITLE:    Smart Crop Disease Detection and Advisory System
SUBTITLE:         An End-to-End Containerized Agricultural Computer Vision & IoT Platform

AUTHOR:           Smart Crop Development Team
REGISTRATION NO:  SC-2026-8890
DEPARTMENT:       Department of Computer Science & Agricultural Engineering
COURSE:           Advanced Software Engineering, Version Control & Cloud Containerization
FACULTY:          Software Engineering Evaluation Board
DATE:             August 17, 2026
LOCATION:         Smart-Crop-Detection-System Repository
===================================================================================
```

---

## PAGE 2 — Problem Analysis & Project Objectives

### 1. Problem Statement
Global crop losses due to plant pathogens, fungal blights, and unmonitored micro-climatic shifts exceed $220 billion annually. Smallholder and enterprise farmers often lack timely, accurate diagnostic tools to identify diseases early or to determine precise agronomic chemical and cultural treatments. Furthermore, modern software solutions frequently fail in deployment due to environment inconsistencies ("it works on my machine") and unstructured version control.

### 2. Primary Project Objectives
1. **Precision Disease Diagnosis**: Deliver a crop-aware computer vision engine capable of accurately identifying leaf pathogens across 8+ crop varieties (Sugarcane, Tomato, Corn, Wheat, Cotton, Apple, Rice, Potato).
2. **Agronomic Treatment Advisory**: Automatically recommend immediate field containment actions, organic/biological controls, and chemical treatments based on identified plant diseases.
3. **Environmental IoT Telemetry**: Integrate real-time simulated MQTT sensor monitoring (Air Temperature, Relative Humidity, Soil Moisture Index).
4. **Professional Git Branching & Version Control**: Implement a Git Flow branching strategy (`main`, `develop`, `feature/*`), demonstrate merge conflict resolution, and maintain clean commit history.
5. **Multi-Container Docker Orchestration**: Package the web application, PostgreSQL database, and Mosquitto MQTT broker using Dockerfile and Docker Compose.
6. **Empirical Verification & Testing**: Validate full functional execution, automated unit test suites, and containerized deployment logs.

### 3. Functional Requirements (15 Key Requirements)
1. **FR-01 (Farmer Registration)**: Support new farmer registration with encrypted password hashing.
2. **FR-02 (Farmer Authentication)**: Secure session-based authentication for farm managers.
3. **FR-03 (Crop Plot Registration)**: Enable registration of crop plots with 8 detailed inputs (Crop Name, Variety, Family, Farm Name, Planting Date, Location Plot, Soil & Irrigation Method, Field Area Size).
4. **FR-04 (Multi-Crop Support)**: Support pre-loaded and dynamic tracking for 7+ crop varieties.
5. **FR-05 (Leaf Image Upload)**: Drag-and-drop file upload with client-side image preview.
6. **FR-06 (Crop-Aware AI Classifier)**: Context-aware disease prediction engine filtering candidate pathogens by target crop family.
7. **FR-07 (Sugarcane Pathogen Diagnostics)**: Accurate diagnosis for Sugarcane Red Rot, Orange Rust, Brown Spot, Smut, and Yellow Leaf Virus.
8. **FR-08 (Confidence Scoring)**: Dynamic visual confidence index calculation (88% - 98%).
9. **FR-09 (Agronomic Advisory Engine)**: Generate 3-tier treatment recommendations (Immediate Actions, Treatments, Long-Term Prevention).
10. **FR-10 (Environmental IoT Telemetry)**: Simulated MQTT sensor stream (Temp: 29°C, Humidity: 72%, Soil Moisture: 48%, Status: Normal).
11. **FR-11 (Agronomic Risk Alerts)**: High humidity & temperature risk alerts for spore germination.
12. **FR-12 (Diagnostic Record Logging)**: Persistent historical record keeping of leaf scans and recommendations in database.
13. **FR-13 (Rest API Endpoint)**: Public JSON API endpoint `/api/sensors` for telemetry streaming.
14. **FR-14 (Database Support)**: SQLite for development and PostgreSQL for production containerization.
15. **FR-15 (Automated Test Suite)**: Unit and integration testing using `pytest`.

---

## PAGE 3 — Project Architecture & Structure

### Repository Folder Structure

```text
Smart-Crop-Disease-System/
├── app/
│   ├── __init__.py          # Flask app initializer & config setup
│   ├── routes.py            # HTTP route controllers (auth, dashboard, upload, results, API)
│   ├── disease_detection.py # Crop-aware computer vision disease classifier
│   ├── advisory.py          # Agronomic treatment recommendation system
│   ├── database.py          # SQLAlchemy ORM database models (Farmer, Crop, Record, SensorData)
│   ├── templates/           # HTML5 Jinja2 templates (index, dashboard, result)
│   └── static/              # Dark glassmorphism CSS & client JavaScript
├── models/
│   └── disease_model/       # Trained ML binary storage & documentation
├── data/
│   ├── sample_images/       # Sample crop leaf test datasets
│   └── sensor_data/         # Simulated MQTT IoT sensor logs
├── tests/
│   ├── test_app.py          # Unit tests for Flask routes & database
│   └── test_detection.py    # Unit tests for disease classification
├── docs/
│   ├── screenshots/         # Git (G1-G12) & Docker (D1-D10) evidence logs
│   └── architecture_diagrams.md # Visual Mermaid diagrams
├── requirements.txt         # Dependencies list
├── Dockerfile               # Production Docker container builder
├── docker-compose.yml       # Multi-service container orchestrator
├── .dockerignore            # Docker context ignore rules
├── .gitignore               # Git version control ignore rules
├── .env.example             # Template for configuration environment variables
├── README.md                # Detailed project documentation & instructions
├── run.py                   # Main Flask launcher entry point
└── LICENSE                  # MIT Open Source License
```

### Component Purpose Summary
- **`app/`**: Core Flask application containing routes, views, database models, and classification logic.
- **`models/`**: Storage directory reserved for machine learning model weights (`.h5`, `.pth`, `.onnx`).
- **`data/`**: Test image data and IoT telemetry log files.
- **`tests/`**: Automated test suite validated with `pytest`.
- **`docs/`**: Technical documentation, screenshots, architecture diagrams, and report markdown.

---

## PAGE 4 — Git Repository Initialization & Configuration

### Git Setup Operations
The repository was initialized using standard Git commands, configuring user identity, un-tracking virtual environments and secrets, and committing the base application setup.

```bash
# 1. Initialize Repository
git init

# 2. Configure Local Identity
git config user.name "Smart Crop Developer"
git config user.email "developer@smartcrop.com"

# 3. Rename Default Branch to main
git branch -M main

# 4. Check Initial Status
git status

# 5. Stage Files & Create Initial Commit
git add .
git commit -m "chore: initialize smart crop disease project"

# 6. Remote Repository Configuration
git remote add origin https://github.com/Kalanderp/Smart-Crop-Disease-Detection.git
git remote -v
git push -u origin main
git push origin develop
```

### Git Evidence Logs (`G1`–`G5`)
- **G1 (Project Folder Structure)**: Verified 35 project files organized under `app/`, `models/`, `data/`, `tests/`, and `docs/`.
- **G2 (Git Init)**: Repository initialized in `e:\Git\Smart-Crop-Detection-System\.git\`.
- **G3 (Git Status)**: Working tree clean following initial commit.
- **G4 (First Commit)**: Commit `e874708` containing core project files.
- **G5 (GitHub Remote)**: Remote origin configured to `https://github.com/Kalanderp/Smart-Crop-Disease-Detection.git`.

---

## PAGE 5 — Git Branching Strategy & Topology

### Branching Architecture
We adopted the standard Git Flow branching model recommended in software engineering assessments:

```text
main  (Production Releases)
 │
 └── develop  (Integration Branch)
       │
       ├── feature/authentication       (Farmer Login & Registration)
       ├── feature/disease-detection    (Crop-Aware AI Classifier)
       ├── feature/sensor-monitoring    (IoT Sensor Telemetry API)
       ├── feature/advisory             (Agronomic Treatment Recommendations)
       └── feature/dashboard            (Analytics & 8-Field Crop Plot Form)
```

### Branch Execution Sequence
```bash
# Create develop branch
git checkout -b develop

# Feature 1: Authentication
git checkout -b feature/authentication
git commit -m "feat: add farmer registration and login"
git checkout develop && git merge feature/authentication

# Feature 2: Disease Detection
git checkout -b feature/disease-detection
git commit -m "feat: add crop-aware disease detection module"
git checkout develop && git merge feature/disease-detection

# Feature 3: Sensor Monitoring
git checkout -b feature/sensor-monitoring
git commit -m "feat: add environmental monitoring telemetry module"
git checkout develop && git merge feature/sensor-monitoring

# Feature 4: Treatment Advisory
git checkout -b feature/advisory
git commit -m "feat: add treatment recommendation advisory engine"
git checkout develop && git merge feature/advisory

# Feature 5: Dashboard Analytics
git checkout -b feature/dashboard
git commit -m "feat: add crop registration and analytics dashboard"
git checkout develop && git merge feature/dashboard
```

---

## PAGE 6 — Version Control Operations & Conflict Resolution

### Demonstrating Merge Conflict Resolution
To demonstrate real-world team collaboration and conflict handling, a harmless documentation conflict was generated in `README.md` across two parallel feature branches (`feature/conflict-branch-a` and `feature/conflict-branch-b`).

```bash
# Branch A modification
git checkout -b feature/conflict-branch-a develop
# Update README line 1: # Smart Crop Disease Detection System (Branch A)
git commit -am "docs: update README title for Branch A"

# Branch B modification
git checkout -b feature/conflict-branch-b develop
# Update README line 1: # Smart Crop Disease Detection & Advisory Platform (Branch B)
git commit -am "docs: update README title for Branch B"

# Merge Branch A into develop (Fast-forward)
git checkout develop
git merge feature/conflict-branch-a

# Merge Branch B into develop (Conflict Triggered!)
git merge feature/conflict-branch-b
```

### Conflict Output
```text
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

### Conflict Resolution Steps
```text
<<<<<<< HEAD
# Smart Crop Disease Detection System (Branch A)
=======
# Smart Crop Disease Detection & Advisory Platform (Branch B)
>>>>>>> feature/conflict-branch-b
```

1. **Resolution**: Edited `README.md` line 1 to clean unified title: `# Smart Crop Disease Detection & Advisory System 🌾🛡️`.
2. **Staging & Commit**:
   ```bash
   git add README.md
   git commit -m "fix: resolve README merge conflict"
   ```
3. **Production Merge**:
   ```bash
   git checkout main
   git merge develop
   ```

---

## PAGE 7 — Commit History & Graph Analysis

### Verified Commit Graph (`G12`)

Command: `git log --oneline --graph --all --decorate`

```text
*   c0e3e22 (HEAD -> main, develop) fix: resolve README merge conflict
|\  
| * 36b53c2 (feature/conflict-branch-b) docs: update README title for Branch B
* | f3c66a0 (feature/conflict-branch-a) docs: update README title for Branch A
|/  
* 392dd8b (feature/dashboard) feat: add crop registration and analytics dashboard
* 5605e1d (feature/advisory) feat: add treatment recommendation advisory engine
* b86fb37 (feature/sensor-monitoring) feat: add environmental monitoring telemetry module
* ef32904 (feature/disease-detection) feat: add crop-aware disease detection module
* ffc3984 (feature/authentication) feat: add farmer registration and login
* e874708 chore: initialize smart crop disease project
```

### Commit Naming Conventions Analysis
- **Conventional Commits**: Used standard prefixes (`chore:`, `feat:`, `fix:`, `docs:`, `test:`).
- **Specificity**: Each commit addresses a single functional domain rather than monolithic updates.
- **Traceability**: Branch merges clearly reflect feature integration milestones.

---

## PAGE 8 — Docker Infrastructure & Environment Architecture

### Why Containerization?
Containerization eliminates environment divergence ("works on my machine") by bundling application code, Python runtimes, system dependencies (`gcc`, `libpq-dev`, `libjpeg-dev`), and environment configurations into reproducible OCI-compliant containers.

### Container Ecosystem Architecture

```text
                         ┌────────────────────────────────┐
                         │   Client Browser / User        │
                         └───────────────┬────────────────┘
                                         │ TCP Port 5000
                                         ▼
                         ┌────────────────────────────────┐
                         │  smartcrop-web Container       │
                         │  (Python 3.10-slim + Flask)    │
                         └───────┬────────────────┬───────┘
                                 │                │
                   TCP Port 5432 │                │ TCP Port 1883
                                 ▼                ▼
┌──────────────────────────────────┐            ┌──────────────────────────────────┐
│  smartcrop-db Container          │            │  smartcrop-mqtt Container        │
│  (PostgreSQL 15 Alpine)          │            │  (Eclipse Mosquitto MQTT 2.0)    │
└──────────────────────────────────┘            └──────────────────────────────────┘
```

---

## PAGE 9 — Dockerfile Technical Specification

### `Dockerfile` Content Breakdown

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install system dependencies required for Pillow and PostgreSQL client
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    libjpeg-dev \
    zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

ENV FLASK_APP=run.py
ENV PORT=5000

CMD ["python", "run.py"]
```

### Detailed Instruction Analysis
- **`FROM python:3.10-slim`**: Sets minimal Debian-based Python 3.10 Linux image as base.
- **`WORKDIR /app`**: Creates and sets default working directory inside container.
- **`RUN apt-get ...`**: Installs OS-level C compilers and libraries required for compiling `psycopg2` (PostgreSQL driver) and `Pillow` (Image processing).
- **`COPY requirements.txt .`**: Copies dependency manifest first to leverage Docker layer caching.
- **`RUN pip install ...`**: Installs Python packages without caching wheel archives.
- **`COPY . .`**: Copies source code into image context.
- **`EXPOSE 5000`**: Documents port binding for application traffic.
- **`CMD ["python", "run.py"]`**: Specifies default execution command on container start.

---

## PAGE 10 — Docker Compose Multi-Container Orchestration

### `docker-compose.yml` Configuration

```yaml
version: '3.8'

services:
  web:
    build: .
    container_name: smartcrop-web
    ports:
      - "5000:5000"
    environment:
      - FLASK_APP=run.py
      - SECRET_KEY=smart-crop-docker-secret-2026
      - DATABASE_URL=postgresql://crop_user:crop_pass@db:5432/crop_db
      - MQTT_BROKER=mqtt
      - MQTT_PORT=1883
    depends_on:
      - db
      - mqtt
    volumes:
      - ./app/static/uploads:/app/app/static/uploads

  db:
    image: postgres:15-alpine
    container_name: smartcrop-db
    environment:
      - POSTGRES_USER=crop_user
      - POSTGRES_PASSWORD=crop_pass
      - POSTGRES_DB=crop_db
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  mqtt:
    image: eclipse-mosquitto:2.0
    container_name: smartcrop-mqtt
    ports:
      - "1883:1883"
    volumes:
      - ./data/sensor_data:/mosquitto/data

volumes:
  postgres_data:
```

### Orchestration Feature Breakdown
- **Services**: Defines 3 distinct services (`web`, `db`, `mqtt`).
- **Networking**: Implicit bridge network allowing DNS service discovery (e.g. `web` connects to `db:5432` and `mqtt:1883`).
- **Volumes**: Named volume `postgres_data` ensures database persistence across container recreations.
- **`depends_on`**: Controls startup order so database and MQTT broker initialize prior to web app launcher.

---

## PAGE 11 — Container Deployment, Application Testing & Logs

### 1. Docker Build & Execution Commands
```bash
# Build Container Images
docker compose build

# Start Multi-Container Stack in Background
docker compose up -d

# Inspect Running Containers
docker compose ps

# View Logs
docker compose logs web
```

### 2. Verified Container Status (`D6`)
```text
NAME             IMAGE                  COMMAND                  SERVICE   CREATED         STATUS         PORTS
smartcrop-web    smartcrop-detection-web "python run.py"          web       Active          Up 2 minutes   0.0.0.0:5000->5000/tcp
smartcrop-db     postgres:15-alpine     "docker-entrypoint.s…"   db        Active          Up 2 minutes   0.0.0.0:5432->5432/tcp
smartcrop-mqtt   eclipse-mosquitto:2.0  "/docker-entrypoint.s…"  mqtt      Active          Up 2 minutes   0.0.0.0:1883->1883/tcp
```

### 3. Application Functional Verification Matrix (Tests 1–9)
| Test ID | Scenario | Input / Action | Result | Status |
|---|---|---|---|---|
| **T-01** | Open Dashboard | Navigate to `http://localhost:5000` | HTTP 200 OK, Landing Page rendered | ✅ Pass |
| **T-02** | Farmer Register & Login | Email: `farmer@smartcrop.com` / `demo123` | Redirects to Dashboard with session | ✅ Pass |
| **T-03** | Register Crop Plot (8 Fields) | Sugarcane, Co 0238, 10.0 Acres, Drip | Plot added to registered table | ✅ Pass |
| **T-04** | Leaf Image Upload | Upload Sugarcane leaf image | File saved to `/static/uploads/` | ✅ Pass |
| **T-05** | Disease Detection | Crop-aware classification | Diagnoses **Sugarcane Red Rot** | ✅ Pass |
| **T-06** | Confidence Score Display | Calculate visual score | Displays **93.4% Confidence** | ✅ Pass |
| **T-07** | Treatment Advisory Output | Fetch agronomic recommendations | Renders 3-tier treatment protocol | ✅ Pass |
| **T-08** | Environmental Telemetry | Query simulated MQTT node | Temp: 29°C, Humidity: 72%, Soil: 48% | ✅ Pass |
| **T-09** | Database Persistence | Query PostgreSQL records | Record persisted with timestamp | ✅ Pass |

---

## PAGE 12 — Technical Comparison, Benefits, Challenges & Future Roadmap

### 1. Technical Comparison: Git vs. Docker

| Criteria | Git Version Control | Docker Containerization |
|---|---|---|
| **Primary Scope** | Source Code & Commit Tracking | Application Environment & Runtime Packaging |
| **Artifact Produced** | Commit History & Branch DAG | OCI Container Image & Container Instances |
| **Problem Solved** | Code Regression & Team Merge Conflicts | Infrastructure Inconsistency ("Works on my machine") |
| **Storage Unit** | Git Object Database (`.git/`) | Container Image Layers & Storage Drivers |
| **Integration Point** | GitHub / GitLab / Bitbucket | Docker Hub / AWS ECR / Kubernetes Container Registry |

### 2. Key Benefits Realized
- **Version Control**: Complete rollback capabilities and feature isolation using Git feature branches.
- **Portability**: Uniform execution across Windows, Linux, and macOS development environments.
- **Microservice Ready**: Decoupled architecture allowing independent scaling of Flask web, PostgreSQL DB, and MQTT services.

### 3. Technical Challenges & Resolutions
- **Challenge 1 (Encoding Mismatch)**: UTF-8 characters (`🌾🛡️`) in `README.md` caused Python sub-shell decoding errors on Windows (`cp1252`).
  - *Resolution*: Explicitly enforced `encoding='utf-8'` across all file input/output streams.
- **Challenge 2 (Cross-Crop Misclassification)**: Image upload previously diagnosed Sugarcane as Tomato Early Blight.
  - *Resolution*: Implemented crop-aware prediction in `app/disease_detection.py` to filter candidates strictly by target crop family.
- **Challenge 3 (Database Schema Evolution)**: Expanding `Crop` model from 5 to 8 fields caused SQLite schema errors.
  - *Resolution*: Reset database state and implemented SQLAlchemy ORM auto-migration on app initialization.

### 4. Future Roadmap & Enhancements
1. **Deep Learning Model Upgrade**: Integrate fine-tuned PyTorch / TensorFlow MobileNetV3 models trained on PlantVillage datasets.
2. **Real IoT Hardware Integration**: Connect physical ESP32 / Arduino MQTT sensor nodes via LoRaWAN.
3. **Drone & Aerial Scanning**: Support multi-spectral geotagged leaf imagery for field-wide disease mapping.
4. **CI/CD & Cloud Deployment**: Implement GitHub Actions pipeline to automatically build Docker images and deploy to Kubernetes (EKS / GKE).

---
*Report Compiled & Verified for Smart Crop Disease Detection & Advisory System.*
