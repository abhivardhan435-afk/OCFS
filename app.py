from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory storage for demo
users = []
courses = []

# Home page
@app.route('/')
def index():
    return render_template('index.html')

# Register page
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        user = {
            'username': request.form['username'],
            'password': request.form['password'],
            'role': request.form['role']
        }
        users.append(user)
        return redirect(url_for('login'))
    return render_template('register.html')

# Login page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        for user in users:
            if user['username'] == username and user['password'] == password:
                return redirect(url_for('dashboard', username=username))
        return "Invalid Credentials"
    return render_template('login.html')

# Dashboard
@app.route('/dashboard/<username>')
def dashboard(username):
    return render_template('dashboard.html', username=username, courses=courses)

# Add course (Instructor only)
@app.route('/add_course', methods=['POST'])
def add_course():
    course_name = request.form['course_name']
    courses.append(course_name)
    return redirect(url_for('dashboard', username=request.form['username']))

if __name__ == '__main__':
    app.run(debug=True)
