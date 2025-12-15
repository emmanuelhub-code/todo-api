from flask import Flask, jsonify, request

# Create Flask application instance
app = Flask(__name__)

# In-memory storage for todos (no database)
# Each todo will be a dictionary
todos = []
next_id = 1  # Used to assign unique IDs to todos


@app.route("/todos", methods=["GET"])
def get_todos():
    """
    GET /todos
    Returns all todos
    """
    return jsonify(todos), 200


@app.route("/todos/<int:todo_id>", methods=["GET"])
def get_todo(todo_id):
    """
    GET /todos/<id>
    Returns a single todo by ID
    """
    for todo in todos:
        if todo["id"] == todo_id:
            return jsonify(todo), 200

    # If todo is not found
    return jsonify({"error": "Todo not found"}), 404


@app.route("/todos", methods=["POST"])
def create_todo():
    """
    POST /todos
    Creates a new todo
    Expected JSON body:
    {
        "title": "Buy groceries",
        "completed": false
    }
    """
    global next_id

    data = request.get_json()

    # Validate input
    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    # Create new todo
    new_todo = {
        "id": next_id,
        "title": data["title"],
        "completed": data.get("completed", False)
    }

    todos.append(new_todo)
    next_id += 1

    return jsonify(new_todo), 201


@app.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    """
    PUT /todos/<id>
    Updates an existing todo
    """
    data = request.get_json()

    for todo in todos:
        if todo["id"] == todo_id:
            # Update fields if they exist in request body
            todo["title"] = data.get("title", todo["title"])
            todo["completed"] = data.get("completed", todo["completed"])

            return jsonify(todo), 200

    return jsonify({"error": "Todo not found"}), 404


@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    """
    DELETE /todos/<id>
    Deletes a todo
    """
    for todo in todos:
        if todo["id"] == todo_id:
            todos.remove(todo)
            return jsonify({"message": "Todo deleted"}), 200

    return jsonify({"error": "Todo not found"}), 404


# Run the Flask app
if __name__ == "__main__":
    app.run(debug=True)
