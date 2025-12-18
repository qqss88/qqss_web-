"""
Flask application for personal website
"""
import json
import os
from datetime import datetime
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'

# File to store todos
TODO_FILE = 'todos.json'


def load_todos():
    """Load todos from JSON file"""
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, 'r') as f:
            return json.load(f)
    return []


def save_todos(todos):
    """Save todos to JSON file"""
    with open(TODO_FILE, 'w') as f:
        json.dump(todos, f, indent=2)


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')


@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')


@app.route('/projects')
def projects():
    """Projects page"""
    return render_template('projects.html')


@app.route('/contact')
def contact():
    """Contact page"""
    return render_template('contact.html')


@app.route('/todo')
def todo():
    """Todo list page"""
    return render_template('todo.html')


@app.route('/api/todos', methods=['GET'])
def get_todos():
    """Get all todos"""
    todos = load_todos()
    return jsonify(todos)


@app.route('/api/todos', methods=['POST'])
def add_todo():
    """Add a new todo"""
    data = request.json
    todos = load_todos()
    
    new_todo = {
        'id': len(todos) + 1,
        'text': data.get('text', ''),
        'completed': False,
        'created_at': datetime.now().isoformat()
    }
    
    todos.append(new_todo)
    save_todos(todos)
    return jsonify(new_todo), 201


@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Update a todo (toggle completion or update text)"""
    todos = load_todos()
    
    for todo in todos:
        if todo['id'] == todo_id:
            if 'completed' in request.json:
                todo['completed'] = request.json['completed']
            if 'text' in request.json:
                todo['text'] = request.json['text']
            save_todos(todos)
            return jsonify(todo)
    
    return jsonify({'error': 'Todo not found'}), 404


@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Delete a todo"""
    todos = load_todos()
    todos = [todo for todo in todos if todo['id'] != todo_id]
    save_todos(todos)
    return jsonify({'message': 'Todo deleted'}), 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

