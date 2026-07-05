import traceback
from flask import jsonify
from loguru import logger
from werkzeug.exceptions import HTTPException
from utils.response import error_response

def init_error_handlers(app):
    @app.errorhandler(Exception)
    def handle_exception(e):
        # Pass through HTTP errors
        if isinstance(e, HTTPException):
            logger.warning(f"HTTP Exception: {e.code} - {e.description}")
            return error_response(message=e.description, status_code=e.code)

        # Log unexpected errors with traceback
        logger.error(f"Unhandled Exception: {str(e)}\n{traceback.format_exc()}")
        
        return error_response(message="An internal server error occurred.", status_code=500)
