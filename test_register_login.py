import urllib.request
import json

# Register
url_reg = "https://skillaura-api.onrender.com/api/v1/auth/register"
data_reg = json.dumps({"name": "Test User", "email": "test4567@test.com", "password": "password123"}).encode('utf-8')
req_reg = urllib.request.Request(url_reg, data=data_reg, headers={'Content-Type': 'application/json'})

try:
    with urllib.request.urlopen(req_reg) as response:
        print(f"Register Status: {response.status}")
        print(f"Register Response: {response.read().decode('utf-8')}")
except urllib.error.HTTPError as e:
    print(f"Register HTTP Error: {e.code}")
    print(f"Register Response: {e.read().decode('utf-8')}")

# Login
url_login = "https://skillaura-api.onrender.com/api/v1/auth/login"
data_login = json.dumps({"email": "test4567@test.com", "password": "password123"}).encode('utf-8')
req_login = urllib.request.Request(url_login, data=data_login, headers={'Content-Type': 'application/json'})

try:
    with urllib.request.urlopen(req_login) as response:
        print(f"\nLogin Status: {response.status}")
        print(f"Login Response: {response.read().decode('utf-8')}")
except urllib.error.HTTPError as e:
    print(f"\nLogin HTTP Error: {e.code}")
    print(f"Login Response: {e.read().decode('utf-8')}")
