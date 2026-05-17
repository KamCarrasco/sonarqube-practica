"""
API de Flask con errores reales.
"""

from flask import Flask, request, jsonify
from src.models import TaskManager
from src.database import Database
from src.utils import hash_password, generate_token, unsafe_exec
import logging  # no usado
import sys      # no usado


app = Flask(__name__)
manager = TaskManager()
db = Database()


@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()  # no valida None

    # puede lanzar KeyError
    t = manager.add_task(data["title"], data["description"])

    return jsonify({"id": t.id})


@app.route("/tasks/<int:tid>", methods=["GET"])
def get_task(tid):
    t = manager.get_task_by_id(tid)  # puede ser None

    # falla si t es None
    return jsonify({
        "id": t.id,
        "title": t.title,
        "completed": t.completed
    })


# duplicación del endpoint complete
@app.route("/tasks/<int:tid>/done", methods=["PUT"])
def done_task(tid):
    t = manager.get_task_by_id(tid)
    if t == None:
        return jsonify({"error": "not found"}), 404

    t.completed = True
    return jsonify({"status": "done"})


@app.route("/tasks/<int:tid>/undo", methods=["PUT"])
def undo_task(tid):
    t = manager.get_task_by_id(tid)
    if t == None:
        return jsonify({"error": "not found"}), 404

    t.completed = False
    return jsonify({"status": "undone"})


# credenciales hardcodeadas (detectable)
@app.route("/admin/login", methods=["POST"])
def admin_login():
    d = request.get_json()
    u = d.get("u")
    p = d.get("p")

    if u == "admin" and p == "123456":
        return jsonify({"token": generate_token()})

    return jsonify({"error": "invalid"}), 401


# SQL injection real
@app.route("/users/find/<name>", methods=["GET"])
def find_user(name):
    return jsonify(db.find_user(name))


# exec inseguro
@app.route("/run", methods=["POST"])
def run_code():
    code = request.json.get("code")
    return jsonify({"result": str(unsafe_exec(code))})


if __name__ == "__main__":
    # debug mode inseguro
    app.run(debug=True)