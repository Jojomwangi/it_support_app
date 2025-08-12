from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_mysqldb import MySQL
import MySQLdb.cursors

app = Flask(__name__)
app.secret_key = 'yoursecretkey'

# MySQL Config
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '66028811Jojo.'  # your MySQL root password here
app.config['MYSQL_DB'] = 'it_support'
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

mysql = MySQL(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    msg = ''
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute('SELECT * FROM users WHERE email = %s AND password = %s', (email, password))
        account = cursor.fetchone()
        if account:
            role = account['role'].strip().lower()
            print(f"DEBUG: Logging in user with role: '{role}'")  # Debug print
            session['loggedin'] = True
            session['id'] = account['id']
            session['role'] = role

            if role == 'employee':
                return redirect(url_for('employee'))
            elif role == 'admin':
                return redirect(url_for('admin'))
            elif role == 'itstaff':
                return redirect(url_for('itstaff'))
            else:
                msg = 'User role not recognized.'
                print(f"DEBUG: Unknown role '{role}'")
        else:
            msg = 'Incorrect email/password!'
    return render_template('login.html', msg=msg)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        role = request.form['role']
        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute('INSERT INTO users (name, email, password, role) VALUES (%s, %s, %s, %s)',
                       (name, email, password, role))
        mysql.connection.commit()
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/employee')
def employee():
    return render_template('employee.html')

@app.route('/itstaff')
def itstaff():
    return render_template('itstaff.html')

@app.route('/admin')
def admin():
    return render_template('admin.html')

# Submit issue (called from form via JS)
@app.route('/submit-issue', methods=['POST'])
def submit_issue():
    data = request.get_json()
    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute(
        'INSERT INTO issues (title, description, floor, department, urgency) VALUES (%s, %s, %s, %s, %s)',
        (data['title'], data['description'], data['floor'], data['department'], data['urgency'])
    )
    mysql.connection.commit()
    return jsonify({"message": "Issue submitted successfully"})

# Return issues as JSON (for IT staff/admin dashboard)
@app.route('/api/issues', methods=['GET'])
def get_issues():
    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute('SELECT * FROM issues ORDER BY timestamp DESC')
    issues = cursor.fetchall()
    return jsonify(issues)

# Update issue status (for IT staff dashboard)
@app.route('/api/issues/<int:issue_id>/status', methods=['PUT'])
def update_issue_status(issue_id):
    new_status = request.json.get('status')
    if new_status not in ['Pending', 'In Progress', 'Resolved']:
        return jsonify({"error": "Invalid status"}), 400

    cursor = mysql.connection.cursor()
    cursor.execute('UPDATE issues SET status = %s WHERE id = %s', (new_status, issue_id))
    mysql.connection.commit()
    return jsonify({"message": "Status updated"})

# Admin API routes
@app.route('/api/users', methods=['GET'])
def get_users():
    cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute('SELECT id, name, email, role FROM users ORDER BY id')
    users = cursor.fetchall()
    return jsonify(users)

@app.route('/api/users/<int:user_id>/role', methods=['PUT'])
def update_user_role(user_id):
    new_role = request.json.get('role')
    if new_role not in ['employee', 'itstaff', 'admin']:
        return jsonify({"error": "Invalid role"}), 400

    cursor = mysql.connection.cursor()
    cursor.execute('UPDATE users SET role = %s WHERE id = %s', (new_role, user_id))
    mysql.connection.commit()
    return jsonify({"message": "Role updated"})

@app.route('/api/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    cursor = mysql.connection.cursor()
    cursor.execute('DELETE FROM users WHERE id = %s', (user_id,))
    mysql.connection.commit()
    return jsonify({"message": "User deleted"})

if __name__ == '__main__':
    app.run(debug=True)
