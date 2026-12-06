import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app import app

def test_gallery_loads():
    client = app.test_client()
    response = client.get('/')
    assert response.status_code == 200

def test_api_loads():
    client = app.test_client()
    response = client.get('/api/memories')
    assert response.status_code == 200

def test_admin_requires_login():
    client = app.test_client()
    response = client.get('/admin')
    assert response.status_code in (302, 303)
