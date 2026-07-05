from bson.objectid import ObjectId
from utils.db import db
from services.gamification_service import GamificationService

class SkillsService:
    @staticmethod
    def get_all_skills():
        skills = list(db.skills.find({}))
        for s in skills:
            s["_id"] = str(s["_id"])
        return skills

    @staticmethod
    def get_roadmap(skill_name):
        return db.roadmaps.find_one({"skill": skill_name}, {"_id": 0})

    @staticmethod
    def get_roadmap_progress(user_id, skill_name):
        progress = db.progress.find_one({
            "user_id": ObjectId(user_id),
            "skill": skill_name,
            "type": "roadmap"
        })
        return progress.get('completed_modules', []) if progress else []

    @staticmethod
    def mark_module_completed(user_id, skill_name, module_index):
        db.progress.update_one(
            {"user_id": ObjectId(user_id), "skill": skill_name, "type": "roadmap"},
            {"$addToSet": {"completed_modules": module_index}},
            upsert=True
        )
        
        db.users.update_one(
            {"_id": ObjectId(user_id)},
            {"$addToSet": {"skills": skill_name}}
        )
        
        hours_to_log = 10
        roadmap = db.roadmaps.find_one({"skill": skill_name})
        if roadmap and "modules" in roadmap and module_index < len(roadmap["modules"]):
            time_str = roadmap["modules"][module_index].get("estimated_time", "1 Week")
            try:
                weeks = int(time_str.split()[0])
                hours_to_log = weeks * 10
            except:
                pass
                
        result = GamificationService.log_activity(
            user_id=user_id,
            action_type="module_completed",
            metadata={
                "skill": skill_name,
                "module_index": module_index,
                "hours": hours_to_log
            }
        )
        
        return {"gamification": result}
