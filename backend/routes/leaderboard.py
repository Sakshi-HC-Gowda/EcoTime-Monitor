"""
Leaderboard API Routes
======================
Organization-level sustainability leaderboard.
"""

from __future__ import annotations

<<<<<<< HEAD
from flask import Blueprint, jsonify, request

from models import SustainabilityScore
from services.leaderboard_service import get_organization_leaderboard
from extensions import db
=======
from uuid import uuid4
from flask import Blueprint, jsonify, request
from sqlalchemy import text

from auth_utils import require_auth, require_organization_access
from extensions import db
from models.sustainability_score import SustainabilityScore
from services.leaderboard_service import (
    get_global_leaderboard,
    global_consent_column_available,
    get_organization_leaderboard,
)
>>>>>>> 4872f898c06c06a6f5f19a1b189c06ca22d4a824


leaderboard_bp = Blueprint(
    "leaderboard",
    __name__,
)


@leaderboard_bp.get("/organizations/<organization_id>/leaderboard")
<<<<<<< HEAD
def get_leaderboard(organization_id: str):
    leaderboard = get_organization_leaderboard(organization_id)

    return jsonify({
        "organizationId": organization_id,
        "leaderboard": leaderboard,
        "totalUsers": len(leaderboard),
    }), 200
@leaderboard_bp.post("/organizations/<organization_id>/leaderboard/opt-in")
def set_leaderboard_opt_in(organization_id: str):
    data = request.get_json(silent=True) or {}

    user_id = data.get("userId")
    enabled = data.get("enabled")

    if not user_id:
        return jsonify({
            "error": "userId is required"
        }), 400
=======
@require_organization_access
def get_leaderboard(organization_id: str):
    """
    Get organization leaderboard.
    Requires caller to be an authenticated member of the organization.
    """
    leaderboard = get_organization_leaderboard(str(organization_id))

    return jsonify({
        "organizationId": str(organization_id),
        "leaderboard": leaderboard,
        "totalUsers": len(leaderboard),
    }), 200


@leaderboard_bp.post("/organizations/<organization_id>/leaderboard/opt-in")
@require_organization_access
def set_leaderboard_opt_in(organization_id: str):
    """
    Set leaderboard opt-in preference for the authenticated user.
    Users cannot modify another user's preference.
    """
    data = request.get_json(silent=True) or {}

    client_user_id = data.get("userId")
    enabled = data.get("enabled")

    # Always derive user identity from the verified authenticated session
    authenticated_user = request.user
    user_id = str(authenticated_user.id)

    # Disallow modifying another user's preference
    if client_user_id is not None and str(client_user_id) != user_id:
        return jsonify({
            "success": False,
            "error": "You cannot change another user's leaderboard preference",
        }), 403
>>>>>>> 4872f898c06c06a6f5f19a1b189c06ca22d4a824

    if not isinstance(enabled, bool):
        return jsonify({
            "error": "enabled must be true or false"
        }), 400

    score = SustainabilityScore.query.filter_by(
        user_id=user_id,
<<<<<<< HEAD
        organization_id=organization_id,
    ).first()

    if score is None:
        return jsonify({
            "error": "Sustainability score not found"
        }), 404

    score.leaderboard_opt_in = enabled
=======
        organization_id=str(organization_id),
    ).first()

    if score is None:
        score = SustainabilityScore(
            id=str(uuid4()),
            user_id=user_id,
            organization_id=str(organization_id),
            score=0.0,
            total_points=0,
            current_streak=0,
            longest_streak=0,
            leaderboard_opt_in=enabled,
        )
        db.session.add(score)
    else:
        score.leaderboard_opt_in = enabled

>>>>>>> 4872f898c06c06a6f5f19a1b189c06ca22d4a824
    db.session.commit()

    return jsonify({
        "userId": user_id,
<<<<<<< HEAD
        "organizationId": organization_id,
=======
        "organizationId": str(organization_id),
>>>>>>> 4872f898c06c06a6f5f19a1b189c06ca22d4a824
        "leaderboardOptIn": score.leaderboard_opt_in,
        "message": (
            "Leaderboard participation enabled"
            if enabled
            else "Leaderboard participation disabled"
        ),
<<<<<<< HEAD
    }), 200
=======
    }), 200


@leaderboard_bp.get("/leaderboard/global")
@require_auth
def get_global_leaderboard_route():
    if not global_consent_column_available():
        return jsonify({
            "success": False,
            "error": "Global leaderboard requires the pending database migration.",
        }), 503
    leaderboard = get_global_leaderboard()
    return jsonify({
        "leaderboard": leaderboard,
        "totalOrganizations": len(leaderboard),
    }), 200


@leaderboard_bp.post("/leaderboard/global/opt-in")
@require_auth
def set_global_leaderboard_opt_in():
    authenticated_user = request.user
    data = request.get_json(silent=True) or {}
    enabled = data.get("enabled")
    if not isinstance(enabled, bool):
        return jsonify({"success": False, "error": "enabled must be true or false"}), 400
    if not global_consent_column_available():
        return jsonify({
            "success": False,
            "error": "Global leaderboard requires the pending database migration.",
        }), 503

    score = SustainabilityScore.query.filter_by(
        user_id=str(authenticated_user.id),
        organization_id=str(authenticated_user.organization_id),
    ).first()
    if score is None:
        score = SustainabilityScore(
            id=str(uuid4()),
            user_id=str(authenticated_user.id),
            organization_id=str(authenticated_user.organization_id),
            score=0.0,
            total_points=0,
            current_streak=0,
            longest_streak=0,
            leaderboard_opt_in=False,
        )
        db.session.add(score)
        db.session.flush()
    db.session.execute(
        text(
            """
            UPDATE sustainability_scores
            SET global_leaderboard_opt_in = :enabled
            WHERE user_id = :user_id
              AND organization_id = :organization_id
            """
        ),
        {
            "enabled": enabled,
            "user_id": str(authenticated_user.id),
            "organization_id": str(authenticated_user.organization_id),
        },
    )
    db.session.commit()

    current_value = db.session.execute(
        text(
            """
            SELECT global_leaderboard_opt_in
            FROM sustainability_scores
            WHERE user_id = :user_id
              AND organization_id = :organization_id
            """
        ),
        {
            "user_id": str(authenticated_user.id),
            "organization_id": str(authenticated_user.organization_id),
        },
    ).scalar()

    return jsonify({
        "success": True,
        "userId": str(authenticated_user.id),
        "globalLeaderboardOptIn": bool(current_value),
        "message": (
            "Global leaderboard participation enabled"
            if enabled
            else "Global leaderboard participation disabled"
        ),
    }), 200
>>>>>>> 4872f898c06c06a6f5f19a1b189c06ca22d4a824
