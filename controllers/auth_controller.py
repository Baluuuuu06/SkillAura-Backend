from flask import request
from services.auth_service import AuthService
from flask_jwt_extended import jwt_required, get_jwt_identity
from utils.response import success_response, error_response

def register():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(field), str) and data[field].strip()
        for field in ('name', 'email', 'password')
    ):
        return error_response(message="Missing required fields", status_code=400)

    success, msg, result = AuthService.register_user(
        data['name'].strip(),
        data['email'].strip(),
        data['password'],
        'student'  # Public sign-up cannot assign privileged roles.
    )
    
    if success:
        return success_response(data=result, message=msg, status_code=201)
    return error_response(message=msg, status_code=400)

def login():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(field), str) and data[field].strip()
        for field in ('email', 'password')
    ):
        return error_response(message="Missing email or password", status_code=400)

    success, msg, result = AuthService.login_user(data['email'].strip(), data['password'])
    if success:
        return success_response(data=result, message=msg, status_code=200)
    return error_response(message=msg, status_code=401)

def google_login():
    data = request.get_json(silent=True)
    token = data.get('token') if isinstance(data, dict) else None
    
    if not isinstance(token, str) or not token.strip():
        return error_response(message="Google token is required", status_code=400)
        
    success, msg, result = AuthService.google_login(token)
    if success:
        return success_response(data=result, message=msg, status_code=200)
    return error_response(message=msg, status_code=401)

@jwt_required(refresh=True)
def refresh_token():
    identity = get_jwt_identity()
    success, msg, result = AuthService.refresh_token(identity)
    if success:
        return success_response(data=result, message=msg, status_code=200)
    return error_response(message=msg, status_code=401)

@jwt_required()
def update_profile():
    user_id = get_jwt_identity()
    data = request.get_json(silent=True)
    
    if not isinstance(data, dict):
        return error_response(message="A JSON object is required", status_code=400)
    success, msg = AuthService.update_profile(user_id, data)
    if success:
        return success_response(message=msg, status_code=200)
    return error_response(message=msg, status_code=400)
