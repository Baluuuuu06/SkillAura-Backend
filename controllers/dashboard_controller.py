from flask_jwt_extended import jwt_required, get_jwt_identity
from services.dashboard_service import DashboardService
from utils.response import success_response, error_response

@jwt_required()
def get_dashboard_stats():
    user_id = get_jwt_identity()
    success, msg, data = DashboardService.get_user_dashboard(user_id)
    if not success:
        return error_response(message=msg, status_code=404)
        
    return success_response(data=data, message=msg, status_code=200)
