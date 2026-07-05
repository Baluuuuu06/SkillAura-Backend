from flask_jwt_extended import get_jwt_identity
from utils.response import success_response, error_response
from utils.db import db

def get_notifications():
    try:
        user_id = get_jwt_identity()
        # Fetch unread notifications, sort by created_at descending
        notifications = list(db.notifications.find({"user_id": user_id, "read": False}).sort("created_at", -1))
        
        # Format for frontend
        for n in notifications:
            if "_id" in n and not isinstance(n["_id"], str):
                n["_id"] = str(n["_id"])
            if "created_at" in n:
                del n["created_at"]
                
        return success_response(data=notifications, message="Notifications fetched successfully.", status_code=200)
    except Exception as e:
        return error_response(message=f"Failed to fetch notifications: {str(e)}", status_code=500)

def mark_notifications_read():
    try:
        user_id = get_jwt_identity()
        db.notifications.update_many({"user_id": user_id, "read": False}, {"$set": {"read": True}})
        return success_response(message="Notifications marked as read.", status_code=200)
    except Exception as e:
        return error_response(message=f"Failed to mark notifications read: {str(e)}", status_code=500)
