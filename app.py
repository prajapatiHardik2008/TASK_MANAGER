from flask import Flask, render_template, request, redirect, url_for
import uuid
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv("SECRET_KEY")

# Simple Python List (Temporary Storage)
tasks_list = []

@app.route('/')
def index():
    # Tasks ko priority aur status ke hisaab se dikhane ke liye
    return render_template('tasks.html', tasks=tasks_list)

@app.route('/tasks', methods=['POST'])
def add_task():
    task_content = request.form.get('content')
    priority = request.form.get('priority', 'Low')
    
    if task_content:
        task_data = {
            'id': str(uuid.uuid4())[:8],
            'content': task_content,
            'priority': priority,
            'status': 'Pending'
        }
        tasks_list.append(task_data)
    
    return redirect(url_for('index'))

@app.route('/tasks/done/<task_id>')
def mark_done(task_id):
    for task in tasks_list:
        if task['id'] == task_id:
            task['status'] = 'Completed'
            break
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)