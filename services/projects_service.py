from utils.db import db

class ProjectsService:
    @staticmethod
    def get_projects(skill_name=None):
        query = {}
        if skill_name:
            query['skill'] = skill_name
        return list(db.projects.find(query, {"_id": 0}))
