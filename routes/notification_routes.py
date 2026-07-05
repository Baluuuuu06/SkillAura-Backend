from flask import Blueprint
from flask_jwt_extended import jwt_required
from controllers.notification_controller import get_notifications, mark_notifications_read

notification_bp = Blueprint('notification_bp', __name__)

@notification_bp.route('/', methods=['GET'])
@jwt_required()
def fetch_notifications():
    return get_notifications()

@notification_bp.route('/read', methods=['POST'])
@jwt_required()
def read_notifications():
    return mark_notifications_read()
