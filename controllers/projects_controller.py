from services.projects_service import ProjectsService
from utils.response import success_response, error_response

def get_projects(skill_name=None):
    projects = ProjectsService.get_projects(skill_name)
    return success_response(data=projects, message="Projects fetched successfully")
