from flask import Blueprint
from flask import jsonify

from services.database_service import DatabaseService

api = Blueprint(
    "api",
    __name__,
    url_prefix="/api"
)

database = DatabaseService()


@api.route("/status")
def status():

    return jsonify({
        "status": "online",
        "engine": "running"
    })


@api.route("/events")
def events():

    return jsonify(
        database.get_latest_events()
    )

@api.route("/statistics")
def statistics():

    events = database.get_all_events()

    stats = {
        "total_events": len(events),
        "handguns": 0,
        "heavy_weapons": 0,
        "critical": 0
    }

    for event in events:

        if event["class_name"] == "Handgun":
            stats["handguns"] += 1
            stats["critical"] += 1

        elif event["class_name"] == "heavy-weapon":
            stats["heavy_weapons"] += 1
            stats["critical"] += 1

    return jsonify(stats)
