from flask import Blueprint, request, jsonify
from models import db, Todo

api = Blueprint('api', __name__)

# GET all todos
@api.route('/api/todos', methods=['GET'])
def get_todos():
    todos = Todo.query.all()
    return jsonify([{
        'id': t.id,
        'title': t.title,
        'complete': t.complete
    } for t in todos]), 200

# GET single todo
@api.route('/api/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    todo = Todo.query.get(todo_id)
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    return jsonify({'id': todo.id, 'title': todo.title, 'complete': todo.complete}), 200

# POST create todo
@api.route('/api/todos', methods=['POST'])
def create_todo():
    data = request.get_json()
    if not data or not data.get('title'):
        return jsonify({'error': 'Title is required'}), 400
    todo = Todo(title=data['title'], complete=False)
    db.session.add(todo)
    db.session.commit()
    return jsonify({'id': todo.id, 'title': todo.title, 'complete': todo.complete}), 201

# PUT update todo
@api.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    todo = Todo.query.get(todo_id)
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    data = request.get_json()
    if 'title' in data:
        todo.title = data['title']
    if 'complete' in data:
        todo.complete = data['complete']
    db.session.commit()
    return jsonify({'id': todo.id, 'title': todo.title, 'complete': todo.complete}), 200

# DELETE todo
@api.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    todo = Todo.query.get(todo_id)
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    db.session.delete(todo)
    db.session.commit()
    return jsonify({'message': 'Todo deleted successfully'}), 200