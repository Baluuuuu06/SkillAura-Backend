from flask_jwt_extended import jwt_required, get_jwt_identity
from services.leaderboard_service import LeaderboardService
from utils.response import success_response, error_response

@jwt_required()
def get_leaderboard():
    data = LeaderboardService.get_leaderboard()
    return success_response(data=data, message="Leaderboard fetched successfully")

@jwt_required()
def get_achievements():
    user_id = get_jwt_identity()
    success, msg, data = LeaderboardService.get_achievements(user_id)
    if not success:
        return error_response(message=msg, status_code=404)
    return success_response(data=data, message=msg)
