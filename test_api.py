import urllib.request
import json

url = "https://skillaura-api.onrender.com/api/v1/auth/google-login"
data = json.dumps({"token": "invalid_token"}).encode('utf-8')

req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})

try:
    with urllib.request.urlopen(req) as response:
        result = response.read().decode('utf-8')
        print(f"Status: {response.status}")
        print(f"Response: {result}")
except urllib.error.HTTPError as e:
    result = e.read().decode('utf-8')
    print(f"HTTP Error: {e.code}")
    print(f"Response: {result}")
except Exception as e:
    print(f"Error: {e}")
