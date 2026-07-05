from flask import request
from flask_jwt_extended import get_jwt, get_jwt_identity
from utils.response import success_response, error_response
from repositories.user_repository import UserRepository
from utils.db import db
from bson.objectid import ObjectId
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
        
        stats = {
            "total_users": 0,
            "total_xp": 0,
            "total_modules": 0,
            "active_streaks": 0
        }
        
        for user in users_cursor:
            user['_id'] = str(user['_id'])
            users_list.append(user)
            
            stats["total_users"] += 1
            stats["total_xp"] += user.get("xp", 0)
            stats["total_modules"] += len(user.get("completed_modules", []))
            if user.get("current_streak", 0) > 0:
                stats["active_streaks"] += 1
            
        return success_response(data={"users": users_list, "stats": stats}, message="Users fetched successfully.", status_code=200)
    except Exception as e:
        return error_response(message=f"Failed to fetch users: {str(e)}", status_code=500)

def delete_user(user_id):
    claims = get_jwt()
    if claims.get('role') != 'admin':
        return error_response(message="Access denied.", status_code=403)
        
    try:
        # Check if the user exists
        user = db.users.find_one({"_id": ObjectId(user_id)})
        if not user:
            return error_response(message="User not found.", status_code=404)
            
        # Prevent admin from deleting themselves
        if str(user_id) == get_jwt_identity():
            return error_response(message="You cannot delete your own admin account.", status_code=400)
            
        db.users.delete_one({"_id": ObjectId(user_id)})
        return success_response(message="User deleted successfully.", status_code=200)
    except Exception as e:
        return error_response(message=f"Failed to delete user: {str(e)}", status_code=500)

def update_user_role(user_id):
    claims = get_jwt()
    if claims.get('role') != 'admin':
        return error_response(message="Access denied.", status_code=403)
        
    try:
        data = request.get_json()
        new_role = data.get('role')
        
        if new_role not in ['student', 'admin']:
            return error_response(message="Invalid role specified.", status_code=400)
            
        user = db.users.find_one({"_id": ObjectId(user_id)})
        if not user:
            return error_response(message="User not found.", status_code=404)
            
        db.users.update_one({"_id": ObjectId(user_id)}, {"$set": {"role": new_role}})
        return success_response(message=f"User role updated to {new_role}.", status_code=200)
    except Exception as e:
        return error_response(message=f"Failed to update user role: {str(e)}", status_code=500)

def get_notifications():
    claims = get_jwt()
    if claims.get('role') != 'admin':
        return error_response(message="Access denied.", status_code=403)
        
    try:
        user_id = get_jwt_identity()
        # Fetch unread notifications, sort by created_at descending
        notifications = list(db.notifications.find({"user_id": user_id, "read": False}).sort("created_at", -1))
        
        # Format for frontend (convert ObjectIds if any, though we used UUIDs)
        for n in notifications:
            if "_id" in n and not isinstance(n["_id"], str):
                n["_id"] = str(n["_id"])
            if "created_at" in n:
                del n["created_at"] # not needed for frontend
                
        return success_response(data=notifications, message="Notifications fetched successfully.", status_code=200)
    except Exception as e:
        return error_response(message=f"Failed to fetch notifications: {str(e)}", status_code=500)

def mark_notifications_read():
    claims = get_jwt()
    if claims.get('role') != 'admin':
        return error_response(message="Access denied.", status_code=403)
        
    try:
        user_id = get_jwt_identity()
        db.notifications.update_many({"user_id": user_id, "read": False}, {"$set": {"read": True}})
        return success_response(message="Notifications marked as read.", status_code=200)
    except Exception as e:
        return error_response(message=f"Failed to mark notifications read: {str(e)}", status_code=500)
