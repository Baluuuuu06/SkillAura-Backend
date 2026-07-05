from flask import jsonify

def success_response(data=None, message="Success", pagination=None, status_code=200):
    return jsonify({
        "success": True,
        "message": message,
        "data": data,
        "pagination": pagination,
        "errors": None
    }), status_code

def error_response(message="An error occurred", errors=None, status_code=400):
    return jsonify({
        "success": False,
        "message": message,
        "data": None,
        "pagination": None,
        "errors": errors
    }), status_code
