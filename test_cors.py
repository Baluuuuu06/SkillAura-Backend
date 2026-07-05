import urllib.request

url = "https://skillaura-api.onrender.com/api/v1/auth/login"
req = urllib.request.Request(url, method="OPTIONS")
req.add_header('Origin', 'https://skill-aura-frontend.vercel.app')
req.add_header('Access-Control-Request-Method', 'POST')
req.add_header('Access-Control-Request-Headers', 'content-type')

try:
    with urllib.request.urlopen(req) as response:
        print(f"Status: {response.status}")
        print(f"Headers: {response.headers}")
except Exception as e:
    print(f"Error: {e}")
