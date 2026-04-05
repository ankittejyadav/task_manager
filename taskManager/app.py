from flask import Flask, request, jsonify
from taskManager.task_service import TaskService

app = Flask(__name__)
task_service = TaskService()


def _task_to_dict(task):
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "created_at": task.created_at.isoformat()
    }


@app.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    title = data.get("title", "")
    description = data.get("description", "")

    try:
        task = task_service.create_task(title, description)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    return jsonify(_task_to_dict(task)), 201


@app.route("/api/tasks", methods=["GET"])
def get_all_tasks():
    tasks = task_service.get_all_tasks()
    return jsonify([_task_to_dict(t) for t in tasks]), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)
