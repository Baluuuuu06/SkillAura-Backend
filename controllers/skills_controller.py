from flask import request
from flask_jwt_extended import jwt_required, get_jwt_identity
from services.skills_service import SkillsService
from utils.response import success_response, error_response

def get_skills():
    skills = SkillsService.get_all_skills()
    return success_response(data=skills, message="Skills fetched successfully")

def get_roadmap(skill_name):
    roadmap = SkillsService.get_roadmap(skill_name)
    if not roadmap:
        return error_response(message="Roadmap not found", status_code=404)
    return success_response(data=roadmap, message="Roadmap fetched successfully")

@jwt_required()
def get_roadmap_progress(skill_name):
    user_id = get_jwt_identity()
    completed = SkillsService.get_roadmap_progress(user_id, skill_name)
    return success_response(data={"completed_modules": completed}, message="Progress fetched successfully")

@jwt_required()
def mark_module_completed():
    user_id = get_jwt_identity()
    data = request.get_json()
    skill_name = data.get('skill')
    module_index = data.get('module_index')
    
    result = SkillsService.mark_module_completed(user_id, skill_name, module_index)
    return success_response(data=result, message="Module marked as completed")
