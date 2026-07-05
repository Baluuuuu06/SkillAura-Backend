from flask import request
from services.auth_service import AuthService
from flask_jwt_extended import jwt_required, get_jwt_identity
from utils.response import success_response, error_response

def register():
    data = request.get_json()
    if not data or not data.get('email') or not data.get('password') or not data.get('name'):
        return error_response(message="Missing required fields", status_code=400)

    success, msg, result = AuthService.register_user(
        data.get('name'), 
        data.get('email'), 
        data.get('password'), 
        data.get('role', 'student')
    )
    
    if success:
        return success_response(data=result, message=msg, status_code=201)
    return error_response(message=msg, status_code=400)

def login():
    data = request.get_json()
    if not data or not data.get('email') or not data.get('password'):
        return error_response(message="Missing email or password", status_code=400)

    success, msg, result = AuthService.login_user(data.get('email'), data.get('password'))
    if success:
        return success_response(data=result, message=msg, status_code=200)
    return error_response(message=msg, status_code=401)

def google_login():
    data = request.get_json()
    token = data.get('token')
    
    if not token:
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
    data = request.get_json()
    
    success, msg = AuthService.update_profile(user_id, data)
    if success:
        return success_response(message=msg, status_code=200)
    return error_response(message=msg, status_code=400)
