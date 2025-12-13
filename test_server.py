# test_server.py
import pytest
import time
from my_server import app, SECRET_KEY
import jwt
import uuid
import datetime

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health(client):
    rv = client.get('/health')
    assert rv.json['ok'] == True

def test_login_generates_token(client):
    rv = client.post('/login', json={'user_id': 'testuser'})
    json_data = rv.get_json()
    assert json_data['ok'] == True
    assert 'token' in json_data
    decoded = jwt.decode(json_data['token'], SECRET_KEY, algorithms=["HS256"])
    assert decoded['user_id'] == 'testuser'

def test_verify_valid_token(client):
    payload = {
        "jti": str(uuid.uuid4()),
        "user_id": 'testuser',
        "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=1)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    rv = client.post('/verify', json={'token': token})
    assert rv.json['valid'] == True

def test_verify_expired_token(client):
    payload = {
        "jti": str(uuid.uuid4()),
        "user_id": 'testuser',
        "exp": datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(seconds=1)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    rv = client.post('/verify', json={'token': token})
    assert rv.json['valid'] == False
    assert 'expired' in rv.json['error'].lower()

def test_protected_valid_token(client):
    payload = {
        "jti": str(uuid.uuid4()),
        "user_id": 'testuser',
        "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=1)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    rv = client.post('/protected', headers={'Authorization': f'Bearer {token}'})
    assert rv.json['ok'] == True
    assert 'authorized' in rv.json['message']

def test_protected_invalid_token(client):
    rv = client.post('/protected', headers={'Authorization': 'Bearer fake'})
    assert rv.json['ok'] == False
    assert rv.status_code == 401