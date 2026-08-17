import unittest
import os
from app import create_app, db
from app.database import Farmer, Crop

class TestSmartCropApp(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = self.app.test_client()

        with self.app.app_context():
            db.create_all()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def test_index_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'SMART CROP DISEASE', response.data)

    def test_farmer_registration_and_login(self):
        # Register farmer with 7 default crop plots
        reg_resp = self.client.post('/register', data={
            'name': 'Test Farmer',
            'email': 'test@farm.com',
            'phone': '1234567890',
            'password': 'password123',
            'farm_name': 'Sunny Acres'
        }, follow_redirects=True)
        self.assertEqual(reg_resp.status_code, 200)
        self.assertIn(b'Sunny Acres', reg_resp.data)
        self.assertIn(b'Basmati 1121', reg_resp.data)

        # Logout
        self.client.get('/logout')

        # Login
        login_resp = self.client.post('/login', data={
            'email': 'test@farm.com',
            'password': 'password123'
        }, follow_redirects=True)
        self.assertEqual(login_resp.status_code, 200)
        self.assertIn(b'Test Farmer', login_resp.data)

    def test_add_crop_8_fields_input(self):
        # Login demo farmer
        self.client.post('/login', data={'email': 'farmer@smartcrop.com', 'password': 'demo123'})

        # Post new crop with 8 field inputs
        resp = self.client.post('/crop/add', data={
            'crop_name': 'Sugarcane',
            'crop_variety': 'Co 0238',
            'crop_type': 'Poaceae',
            'farm_name': 'Green Valley Farm',
            'planting_date': '2026-08-10',
            'location': 'South Plot G',
            'soil_irrigation': 'Clay Soil - Drip',
            'field_area': '10.0 Acres'
        }, follow_redirects=True)
        self.assertEqual(resp.status_code, 200)
        self.assertIn(b'Sugarcane', resp.data)
        self.assertIn(b'Co 0238', resp.data)
        self.assertIn(b'10.0 Acres', resp.data)

    def test_sensor_api(self):
        response = self.client.get('/api/sensors')
        self.assertEqual(response.status_code, 200)
        json_data = response.get_json()
        self.assertIn('temperature', json_data)
        self.assertIn('humidity', json_data)
        self.assertEqual(json_data['temperature'], 29.0)
        self.assertEqual(json_data['humidity'], 72.0)

if __name__ == '__main__':
    unittest.main()
