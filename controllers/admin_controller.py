from flask_jwt_extended import get_jwt, get_jwt_identity
from utils.response import success_response, error_response
from repositories.user_repository import UserRepository
from utils.db import db

def get_all_users():
    # Verify Admin Role
    claims = get_jwt()
    if claims.get('role') != 'admin':
        return error_response(message="Access denied. Admin privileges required.", status_code=403)
        
    try:
        # Fetch all users, excluding the password field
        users_cursor = db.users.find({}, {"password": 0})
        users_list = []
        
        for user in users_cursor:
            user['_id'] = str(user['_id'])
            users_list.append(user)
            
        return success_response(data=users_list, message="Users fetched successfully.", status_code=200)
    except Exception as e:
        return error_response(message=f"Failed to fetch users: {str(e)}", status_code=500)
