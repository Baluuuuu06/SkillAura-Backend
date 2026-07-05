from flask import Blueprint
from flask_jwt_extended import jwt_required
from controllers.admin_controller import (
    get_all_users, delete_user, update_user_role, send_announcement,
    create_skill, update_skill, delete_skill,
    create_project, update_project, delete_project
)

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

@admin_bp.route('/announcements', methods=['POST'])
@jwt_required()
def create_announcement():
    return send_announcement()

# --- CMS Routes ---

@admin_bp.route('/skills', methods=['POST'])
@jwt_required()
def add_skill():
    return create_skill()

@admin_bp.route('/skills/<skill_id>', methods=['PUT'])
@jwt_required()
def edit_skill(skill_id):
    return update_skill(skill_id)

@admin_bp.route('/skills/<skill_id>', methods=['DELETE'])
@jwt_required()
def remove_skill(skill_id):
    return delete_skill(skill_id)

@admin_bp.route('/projects', methods=['POST'])
@jwt_required()
def add_project():
    return create_project()

@admin_bp.route('/projects/<project_id>', methods=['PUT'])
@jwt_required()
def edit_project(project_id):
    return update_project(project_id)

@admin_bp.route('/projects/<project_id>', methods=['DELETE'])
@jwt_required()
def remove_project(project_id):
    return delete_project(project_id)
