from flask import Blueprint, jsonify

from services.database_service import DatabaseService
from services.system_service import SystemService

api = Blueprint(
    "api",
    __name__,
    url_prefix="/api"
)

database = DatabaseService()
system = SystemService()


# =====================================================
# SYSTEM STATUS
# =====================================================

@api.route("/status")
def status():

    return jsonify(
        system.get_status()
    )


# =====================================================
# EVENTS
# =====================================================

@api.route("/events")
def events():

    return jsonify(
        database.get_latest_events()
    )


# =====================================================
# STATISTICS
# =====================================================

@api.route("/statistics")
def statistics():

    events = database.get_all_events()

    stats = {
        "total_events": len(events),
        "critical": 0,
        "high": 0,
        "medium": 0,
        "low": 0,
        "classes": {}
    }

    for event in events:

        class_name = event["class_name"]

        # Count each detected class
        stats["classes"][class_name] = (
            stats["classes"].get(class_name, 0) + 1
        )

        # Threat classification
        if class_name in ["Handgun", "heavy-weapon", "fire"]:
            stats["critical"] += 1

        elif class_name == "smoke":
            stats["high"] += 1

        else:
            stats["low"] += 1

    return jsonify(stats)