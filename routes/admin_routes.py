from flask import Blueprint
from flask_jwt_extended import jwt_required
from controllers.admin_controller import get_all_users

admin_bp = Blueprint('admin_bp', __name__)

@admin_bp.route('/users', methods=['GET'])
@jwt_required()
def fetch_users():
    return get_all_users()
