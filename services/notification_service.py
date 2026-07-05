import datetime
from utils.db import db
from loguru import logger
import uuid

class NotificationService:
    @staticmethod
    def notify_admins(message):
        try:
            # Find all admins
            admins = db.users.find({"role": "admin"})
            admin_ids = [str(admin["_id"]) for admin in admins]
            
            if not admin_ids:
                return False
                
            notifications = []
            for admin_id in admin_ids:
                notifications.append({
                    "_id": str(uuid.uuid4()),
                    "user_id": admin_id,
                    "text": message,
                    "time": datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"),
                    "read": False,
                    "created_at": datetime.datetime.utcnow()
                })
                
            if notifications:
                db.notifications.insert_many(notifications)
                logger.info(f"Notified {len(admin_ids)} admins: {message}")
                
            return True
        except Exception as e:
            logger.error(f"Failed to send admin notifications: {str(e)}")
            return False

    @staticmethod
    def notify_all_users(message):
        try:
            # Find all users
            users = db.users.find({})
            user_ids = [str(user["_id"]) for user in users]
            
            if not user_ids:
                return False
                
            notifications = []
            for uid in user_ids:
                notifications.append({
                    "_id": str(uuid.uuid4()),
                    "user_id": uid,
                    "text": f"📢 Announcement: {message}",
                    "time": datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"),
                    "read": False,
                    "created_at": datetime.datetime.utcnow()
                })
                
            if notifications:
                db.notifications.insert_many(notifications)
                logger.info(f"Sent announcement to {len(user_ids)} users: {message}")
                
            return True
        except Exception as e:
            logger.error(f"Failed to send global announcement: {str(e)}")
            return False
