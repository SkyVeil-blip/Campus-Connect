import os
from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory
from postgrest import APIError
from supabase import Client, create_client
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
FRONTEND_DIR = Path(__file__).resolve().parent.parent / "Frontend"

supabase_url = os.environ.get("SUPABASE_URL")
supabase_key = os.environ.get("SUPABASE_PUBLISHABLE_KEY")
if not supabase_url or not supabase_key:
    raise RuntimeError("Set SUPABASE_URL and SUPABASE_PUBLISHABLE_KEY in the environment.")

supabase: Client = create_client(supabase_url, supabase_key)


@app.after_request
def add_cors_headers(response):
    """Allow browser requests from any origin without using a CORS package."""
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, X-User-Id"
    response.headers["Access-Control-Max-Age"] = "86400"
    return response


def api_error(message, status):
    return jsonify({"error": message}), status


def database_error(error):
    return api_error(getattr(error, "message", str(error)), 500)


@app.route("/", methods=["GET"])
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/api/events", methods=["GET"])
def browse_events():
    try:
        response = supabase.table("events").select("*").execute()
        return jsonify(response.data), 200
    except APIError as error:
        return database_error(error)


@app.route("/api/events/<event_id>", methods=["GET"])
def event_details(event_id):
    try:
        response = (
            supabase.table("events")
            .select("*")
            .eq("id", event_id)
            .limit(1)
            .execute()
        )
        if not response.data:
            return api_error("Event not found.", 404)
        return jsonify(response.data[0]), 200
    except APIError as error:
        return database_error(error)


@app.route("/api/events", methods=["POST"])
def create_event():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return api_error("Request body must be a JSON object.", 400)

    organizer_id = payload.get("organizer_id")
    title = payload.get("title")
    capacity = payload.get("capacity")
    if not organizer_id or not isinstance(title, str) or not title.strip():
        return api_error("organizer_id and a non-empty title are required.", 400)
    if capacity is not None and (not isinstance(capacity, int) or capacity < 1):
        return api_error("capacity must be a positive whole number.", 400)

    try:
        user_response = (
            supabase.table("users")
            .select("id")
            .eq("id", organizer_id)
            .limit(1)
            .execute()
        )
        if not user_response.data:
            return api_error("Organizer user not found.", 404)

        event = {
            "organizer_id": organizer_id,
            "title": title.strip(),
            "status": payload.get("status") or "upcoming",
        }
        if capacity is not None:
            event["capacity"] = capacity
        created = supabase.table("events").insert(event).execute()
        return jsonify(created.data[0]), 201
    except APIError as error:
        return database_error(error)


@app.route("/api/registrations", methods=["POST"])
def create_registration():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return api_error("Request body must be a JSON object.", 400)

    user_id = payload.get("user_id")
    event_id = payload.get("event_id")
    if not user_id or not event_id:
        return api_error("Both user_id and event_id are required.", 400)

    try:
        event_response = (
            supabase.table("events")
            .select("id, capacity")
            .eq("id", event_id)
            .limit(1)
            .execute()
        )
        if not event_response.data:
            return api_error("Event not found.", 404)

        user_response = (
            supabase.table("users")
            .select("id")
            .eq("id", user_id)
            .limit(1)
            .execute()
        )
        if not user_response.data:
            return api_error("User not found.", 404)

        existing = (
            supabase.table("registrations")
            .select("id")
            .eq("user_id", user_id)
            .eq("event_id", event_id)
            .limit(1)
            .execute()
        )
        if existing.data:
            return api_error("User is already registered for this event.", 409)

        capacity = event_response.data[0].get("capacity")
        if capacity is not None:
            registrations = (
                supabase.table("registrations")
                .select("id")
                .eq("event_id", event_id)
                .execute()
            )
            if len(registrations.data) >= capacity:
                return api_error("Event is at capacity.", 409)

        created = (
            supabase.table("registrations")
            .insert({"user_id": user_id, "event_id": event_id})
            .execute()
        )
        return jsonify(created.data[0]), 201
    except APIError as error:
        return database_error(error)


@app.route("/api/me/registrations", methods=["GET"])
def my_registrations():
    # No login is used: the caller supplies their user ID as a query parameter
    # or X-User-Id header. This value is not verified as the caller's identity.
    user_id = request.args.get("user_id") or request.headers.get("X-User-Id")
    if not user_id:
        return api_error("Provide user_id as a query parameter or X-User-Id header.", 400)

    try:
        registrations = (
            supabase.table("registrations")
            .select("*")
            .eq("user_id", user_id)
            .execute()
        ).data
        event_ids = list({row["event_id"] for row in registrations})
        events = []
        if event_ids:
            events = (
                supabase.table("events")
                .select("*")
                .in_("id", event_ids)
                .execute()
            ).data
        events_by_id = {event["id"]: event for event in events}
        result = [
            {**registration, "event": events_by_id.get(registration["event_id"])}
            for registration in registrations
        ]
        return jsonify(result), 200
    except APIError as error:
        return database_error(error)


@app.route("/api/events/<event_id>/registrations", methods=["GET"])
def event_registrations(event_id):
    # This checks the supplied organizer ID against the event, but without
    # authentication anyone can claim an organizer ID in this request.
    organizer_id = request.args.get("organizer_id") or request.headers.get("X-User-Id")
    if not organizer_id:
        return api_error("Provide organizer_id as a query parameter or X-User-Id header.", 400)

    try:
        event_response = (
            supabase.table("events")
            .select("id, organizer_id")
            .eq("id", event_id)
            .limit(1)
            .execute()
        )
        if not event_response.data:
            return api_error("Event not found.", 404)
        if event_response.data[0].get("organizer_id") != organizer_id:
            return api_error("Only the event organizer can view registrations.", 403)

        registrations = (
            supabase.table("registrations")
            .select("id, user_id, event_id, created_at")
            .eq("event_id", event_id)
            .execute()
        ).data
        user_ids = list({row["user_id"] for row in registrations})
        users = []
        if user_ids:
            users = (
                supabase.table("users")
                .select("id, email, role")
                .in_("id", user_ids)
                .execute()
            ).data
        users_by_id = {user["id"]: user for user in users}
        result = [
            {**registration, "user": users_by_id.get(registration["user_id"])}
            for registration in registrations
        ]
        return jsonify(result), 200
    except APIError as error:
        return database_error(error)


if __name__ == "__main__":
    app.run(debug=True)
