import sys
import os

# Add the parent directory to sys.path so we can import app modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app
from services.auth_service import AuthService

def create_admin():
    with app.app_context():
        print("Creating admin user...")
        success, msg, result = AuthService.register_user(
            name="Admin User",
            email="admin@skillaura.com",
            password="admin123",
            role="admin"
        )
        
        if success:
            print("Admin user created successfully!")
        else:
            print(f"Failed or already exists: {msg}")

if __name__ == "__main__":
    create_admin()
