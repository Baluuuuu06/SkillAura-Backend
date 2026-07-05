from flask import Blueprint
from flask_jwt_extended import jwt_required
from controllers.admin_controller import get_all_users, delete_user, update_user_role, get_notifications, mark_notifications_read

admin_bp = Blueprint('admin_bp', __name__)

@admin_bp.route('/users', methods=['GET'])
@jwt_required()
def fetch_users():
    return get_all_users()

@admin_bp.route('/users/<user_id>', methods=['DELETE'])
@jwt_required()
def remove_user(user_id):
    return delete_user(user_id)

@admin_bp.route('/users/<user_id>/role', methods=['PUT'])
@jwt_required()
def change_role(user_id):
    return update_user_role(user_id)

@admin_bp.route('/notifications', methods=['GET'])
@jwt_required()
def fetch_notifications():
    return get_notifications()

@admin_bp.route('/notifications/read', methods=['POST'])
@jwt_required()
def read_notifications():
    return mark_notifications_read()
