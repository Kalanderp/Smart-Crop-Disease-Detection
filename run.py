"""
Launcher script for Smart Crop Disease Detection & Advisory System
"""
import os
from dotenv import load_dotenv
from app import create_app, db

# Load environment variables from .env if present
load_dotenv()

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
