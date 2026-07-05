from utils.db import db

class ProjectsService:
    @staticmethod
    def get_projects(skill_name=None):
        query = {}
        if skill_name:
            query['skill'] = skill_name
        projects = list(db.projects.find(query))
        for p in projects:
            p["_id"] = str(p["_id"])
        return projects
