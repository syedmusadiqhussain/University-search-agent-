# -*- coding: utf-8 -*-
"""
Search Routes — Day 2-3 upgrade
POST /search_universities
GET  /results/<user_id>
GET  /results/<user_id>/history
"""

from flask import Blueprint, request, jsonify
from werkzeug.exceptions import BadRequest
from services.university_service import UniversityService

search_bp = Blueprint("search", __name__)
_svc = None

def get_service():
    """Lazy initialization of university service."""
    global _svc
    if _svc is None:
        _svc = UniversityService()
    return _svc


@search_bp.route("/search_universities", methods=["POST"])
def search_universities():
    """Run a full university search for a user."""
    try:
        body = request.get_json()
        if not body:
            return jsonify({"error": "Request body is required"}), 400
        if not isinstance(body, dict):
            return jsonify({"error": "Request body must be JSON object"}), 400
        user_id = body.get("user_id")
        if not user_id:
            return jsonify({"error": "user_id is required"}), 400
        preferences = body.get("preferences", {})
        if preferences is not None and not isinstance(preferences, dict):
            return jsonify({"error": "preferences must be an object"}), 400
        result = get_service().search_universities(user_id, preferences or {})
        return jsonify({"success": True, "data": result}), 200

    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except BadRequest as e:
        return jsonify({"error": "Invalid JSON"}), 400
    except Exception as e:
        return jsonify({"error": f"Internal server error: {e}"}), 500


@search_bp.route("/results/<user_id>", methods=["GET"])
def get_latest(user_id):
    """Return the single most-recent search result."""
    try:
        result = get_service().get_latest_results(user_id)
        if not result:
            return jsonify({"success": False, "message": "No results found"}), 404
        return jsonify({"success": True, "data": result}), 200
    except Exception as e:
        return jsonify({"error": f"Internal server error: {e}"}), 500


@search_bp.route("/results/<user_id>/history", methods=["GET"])
def get_history(user_id):
    """
    Return ALL search results for a user (newest first).
    Optional query param: ?limit=5
    """
    try:
        limit = request.args.get("limit", 10, type=int)
        client = get_service().supabase
        resp = (
            client.table("university_results")
            .select("*")
            .eq("user_id", user_id)
            .order("created_at", desc=True)
            .limit(limit)
            .execute()
        )
        if not resp.data:
            return jsonify({"success": False, "message": "No history found"}), 404

        return jsonify({
            "success": True,
            "total": len(resp.data),
            "data": resp.data
        }), 200
    except Exception as e:
        return jsonify({"error": f"Internal server error: {e}"}), 500
