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

from services.notification_service import NotificationService

def send_announcement():
    claims = get_jwt()
    if claims.get('role') != 'admin':
        return error_response(message="Access denied.", status_code=403)
        
    try:
        data = request.get_json()
        message = data.get('message')
        
        if not message:
            return error_response(message="Announcement message is required.", status_code=400)
            
        success = NotificationService.notify_all_users(message)
        
        if success:
            return success_response(message="Announcement sent to all users.", status_code=200)
        else:
            return error_response(message="Failed to send announcement to some users.", status_code=500)
            
    except Exception as e:
        return error_response(message=f"Failed to send announcement: {str(e)}", status_code=500)

# --- CMS: Skills ---

def create_skill():
    claims = get_jwt()
    if claims.get('role') != 'admin': return error_response(message="Access denied.", status_code=403)
    try:
        data = request.get_json()
        if not data.get('name'): return error_response(message="Skill name is required.", status_code=400)
        
        # Check if exists
        if db.skills.find_one({"name": data['name']}):
            return error_response(message="Skill already exists.", status_code=400)
            
        result = db.skills.insert_one(data)
        data['_id'] = str(result.inserted_id)
        return success_response(data=data, message="Skill created successfully.", status_code=201)
    except Exception as e:
        return error_response(message=f"Failed to create skill: {str(e)}", status_code=500)

def update_skill(skill_id):
    claims = get_jwt()
    if claims.get('role') != 'admin': return error_response(message="Access denied.", status_code=403)
    try:
        data = request.get_json()
        if '_id' in data: del data['_id']
        from bson.objectid import ObjectId
        
        result = db.skills.update_one({"_id": ObjectId(skill_id)}, {"$set": data})
        if result.matched_count == 0:
            return error_response(message="Skill not found.", status_code=404)
            
        updated_skill = db.skills.find_one({"_id": ObjectId(skill_id)})
        updated_skill['_id'] = str(updated_skill['_id'])
        return success_response(data=updated_skill, message="Skill updated successfully.")
    except Exception as e:
        return error_response(message=f"Failed to update skill: {str(e)}", status_code=500)

def delete_skill(skill_id):
    claims = get_jwt()
    if claims.get('role') != 'admin': return error_response(message="Access denied.", status_code=403)
    try:
        from bson.objectid import ObjectId
        result = db.skills.delete_one({"_id": ObjectId(skill_id)})
        if result.deleted_count == 0:
            return error_response(message="Skill not found.", status_code=404)
        return success_response(message="Skill deleted successfully.")
    except Exception as e:
        return error_response(message=f"Failed to delete skill: {str(e)}", status_code=500)

# --- CMS: Projects ---

def create_project():
    claims = get_jwt()
    if claims.get('role') != 'admin': return error_response(message="Access denied.", status_code=403)
    try:
        data = request.get_json()
        if not data.get('title') or not data.get('skill'): 
            return error_response(message="Title and skill are required.", status_code=400)
            
        result = db.projects.insert_one(data)
        data['_id'] = str(result.inserted_id)
        return success_response(data=data, message="Project created successfully.", status_code=201)
    except Exception as e:
        return error_response(message=f"Failed to create project: {str(e)}", status_code=500)

def update_project(project_id):
    claims = get_jwt()
    if claims.get('role') != 'admin': return error_response(message="Access denied.", status_code=403)
    try:
        data = request.get_json()
        if '_id' in data: del data['_id']
        from bson.objectid import ObjectId
        
        result = db.projects.update_one({"_id": ObjectId(project_id)}, {"$set": data})
        if result.matched_count == 0:
            return error_response(message="Project not found.", status_code=404)
            
        updated_project = db.projects.find_one({"_id": ObjectId(project_id)})
        updated_project['_id'] = str(updated_project['_id'])
        return success_response(data=updated_project, message="Project updated successfully.")
    except Exception as e:
        return error_response(message=f"Failed to update project: {str(e)}", status_code=500)

def delete_project(project_id):
    claims = get_jwt()
    if claims.get('role') != 'admin': return error_response(message="Access denied.", status_code=403)
    try:
        from bson.objectid import ObjectId
        result = db.projects.delete_one({"_id": ObjectId(project_id)})
        if result.deleted_count == 0:
            return error_response(message="Project not found.", status_code=404)
        return success_response(message="Project deleted successfully.")
    except Exception as e:
        return error_response(message=f"Failed to delete project: {str(e)}", status_code=500)
