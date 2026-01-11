from flask import Blueprint, render_template, request, jsonify
from app.core.orchestrator import Orchestrator

main = Blueprint("main", __name__)
orchestrator = Orchestrator()


@main.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@main.route("/scan", methods=["POST"])
def scan():
    payload = {}

    if request.form.get("query"):
        payload["query"] = request.form.get("query")

    if "image" in request.files:
        payload["image"] = request.files["image"]

    result = orchestrator.run_scan(payload)
    return jsonify(result)