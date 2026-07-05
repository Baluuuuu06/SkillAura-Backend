from flask_jwt_extended import jwt_required, get_jwt_identity
from services.analytics_service import AnalyticsService
from utils.response import success_response

@jwt_required()
def get_user_analytics():
    user_id = get_jwt_identity()
    data = AnalyticsService.get_user_analytics(user_id)
    return success_response(data=data, message="Analytics fetched successfully")
