import requests

BASE_URL = "https://inputchannel.cogniquest.ai/InvIDPApi/login"

# Optional headers (many APIs require this)
HEADERS = {
    "Content-Type": "application/json"
}

# ✅ Test successful login
def test_signin_success():
    payload = {
        "email": "ifs_user@cogniquest.ai",
        "password": "ifs@123"
    }
    response = requests.post(BASE_URL, json=payload, headers=HEADERS)
    
    assert response.status_code == 200   # Login should succeed
    json_data = response.json()
    print(json_data)                     # Optional: see the full response
    assert "token" in json_data or "access_token" in json_data  # Token returned

# ❌ Test login with wrong password
def test_signin_wrong_password():
    payload = {
        "email": "ifs_user@cogniquest.ai",
        "password": "wrong_password"
    }
    response = requests.post(BASE_URL, json=payload, headers=HEADERS)
    
    assert response.status_code == 401   # Unauthorized
    json_data = response.json()
    assert "error" in json_data

# ❌ Test login with missing email
def test_signin_missing_email():
    payload = {
        "password": "ifs@123"
    }
    response = requests.post(BASE_URL, json=payload, headers=HEADERS)
    
    assert response.status_code == 400   # Bad request
    json_data = response.json()
    assert "error" in json_data

# ❌ Test login with missing password
def test_signin_missing_password():
    payload = {
        "email": "ifs_user@cogniquest.ai"
    }
    response = requests.post(BASE_URL, json=payload, headers=HEADERS)
    
    assert response.status_code == 400
    json_data = response.json()
    assert "error" in json_data
