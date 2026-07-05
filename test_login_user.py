import urllib.request
import json

url_login = "https://skillaura-api.onrender.com/api/v1/auth/login"
data_login = json.dumps({"email": "balupasumarthi0611@gmail.com", "password": "password"}).encode('utf-8')
req_login = urllib.request.Request(url_login, data=data_login, headers={'Content-Type': 'application/json'})

try:
    with urllib.request.urlopen(req_login) as response:
        print(f"\nLogin Status: {response.status}")
        print(f"Login Response: {response.read().decode('utf-8')}")
except urllib.error.HTTPError as e:
    print(f"\nLogin HTTP Error: {e.code}")
    print(f"Login Response: {e.read().decode('utf-8')}")
