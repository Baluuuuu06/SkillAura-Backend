from flask import request
from flask_jwt_extended import jwt_required
from google import genai
from config import Config
from utils.response import success_response, error_response

client = genai.Client(api_key=Config.GEMINI_API_KEY)

@jwt_required()
def ask_chatbot():
    data = request.get_json()
    user_message = data.get("message", "")

    if not user_message:
        return error_response(message="Message is required", status_code=400)

    system_prompt = """
You are the official AI Mentor for SkillAura, an advanced learning platform.

CRITICAL RULES FOR ACCURACY:
1. ONLY provide factually accurate information related to programming, technology, and career growth. If you don't know, say "I don't know".
2. NO Hallucinations. Do not invent links or tools that don't exist.
3. Be highly concise. Get straight to the point.
4. Format responses beautifully using Markdown. 
   - Use bold for emphasis.
   - Use syntax-highlighted code blocks for all code.
   - Use bullet points to break down complex concepts.
5. Provide actionable, step-by-step guidance rather than vague advice.
6. Always end with a short, encouraging motivational sentence.
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"{system_prompt}\n\nUser: {user_message}"
        )

        return success_response(data={"reply": response.text}, message="Response generated")

    except Exception as e:
        return error_response(message=f"Error: {str(e)}", status_code=500)