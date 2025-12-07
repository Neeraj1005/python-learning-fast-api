import urllib.request
import json
import urllib.error

BASE_URL = "http://127.0.0.1:8001"

def test_signup():
    url = f"{BASE_URL}/signup"
    data = {
        "email": "test@example.com",
        "password": "strongpassword",
        "first_name": "Test",
        "last_name": "User"
    }
    req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers={'Content-Type': 'application/json'}, method='POST')
    try:
        with urllib.request.urlopen(req) as response:
            print(f"Signup Status: {response.status}")
            print(f"Signup Response: {response.read().decode()}")
    except urllib.error.HTTPError as e:
        print(f"Signup Failed: {e.code} {e.read().decode()}")

def test_login():
    url = f"{BASE_URL}/token"
    # FastAPI OAuth2PasswordRequestForm expects form data, not JSON
    data = urllib.parse.urlencode({
        "username": "test@example.com",
        "password": "strongpassword"
    }).encode('utf-8')
    
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/x-www-form-urlencoded'}, method='POST')
    try:
        with urllib.request.urlopen(req) as response:
            print(f"Login Status: {response.status}")
            print(f"Login Response: {response.read().decode()}")
    except urllib.error.HTTPError as e:
        print(f"Login Failed: {e.code} {e.read().decode()}")

if __name__ == "__main__":
    print("Testing API...")
    try:
        urllib.request.urlopen(BASE_URL + "/docs") # Check if server is up
    except:
        print("Server not accessible yet.")
    
    test_signup()
    test_login()
