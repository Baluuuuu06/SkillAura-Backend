from flask import request
from flask_jwt_extended import jwt_required, get_jwt_identity
from services.quiz_service import QuizService
from utils.response import success_response, error_response

def get_quiz(skill_name):
    # Generates a quiz dynamically pulling 5 random questions for the skill/topic
    quiz_data = QuizService.generate_quiz(skill_name, count=5)
    if not quiz_data or len(quiz_data["questions"]) == 0:
        return error_response(message="No questions available for this topic", status_code=404)
    return success_response(data=quiz_data, message="Quiz generated successfully")

@jwt_required()
def submit_quiz():
    user_id = get_jwt_identity()
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return error_response(message="A JSON object is required", status_code=400)
    
    skill = data.get('skill', '')
    submitted_answers = data.get('answers', [])
    
    if not isinstance(skill, str) or not skill.strip() or not isinstance(submitted_answers, list) or not submitted_answers:
        return error_response(message="Skill and answers are required", status_code=400)
        
    try:
        result = QuizService.grade_quiz(user_id, skill.strip(), submitted_answers)
    except ValueError as exc:
        return error_response(message=str(exc), status_code=400)
    
    return success_response(data={"result": result}, message="Quiz submitted successfully")
