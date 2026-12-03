"""
Employee Microservice
Runs on port 5001
"""
import sqlite3
import json
import os
from flask import Flask, jsonify, request

app = Flask(__name__)
DB_PATH = 'employee_service.db'

def init_db():
    """Initialize database with schema and sample data"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            salary REAL NOT NULL,
            department_id INTEGER NOT NULL,
            designation TEXT NOT NULL
        )
    ''')
    
    # Check if table is empty
    cursor.execute('SELECT COUNT(*) FROM employees')
    if cursor.fetchone()[0] == 0:
        # Insert sample data
        sample_employees = [
            ('John Doe', 'john@example.com', 50000, 1, 'Software Engineer'),
            ('Jane Smith', 'jane@example.com', 55000, 1, 'Senior Engineer'),
            ('Mike Johnson', 'mike@example.com', 45000, 2, 'Project Manager'),
            ('Sarah Williams', 'sarah@example.com', 48000, 2, 'HR Coordinator'),
            ('Tom Brown', 'tom@example.com', 60000, 3, 'Sales Lead'),
        ]
        cursor.executemany(
            'INSERT INTO employees (name, email, salary, department_id, designation) VALUES (?, ?, ?, ?, ?)',
            sample_employees
        )
        print("Sample employee data inserted")
    
    conn.commit()
    conn.close()

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'employee-service'}), 200

@app.route('/api/employees', methods=['GET'])
def get_all_employees():
    """Get all employees"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, email, salary, department_id, designation FROM employees')
        employees = []
        for row in cursor.fetchall():
            employees.append({
                'id': row[0],
                'name': row[1],
                'email': row[2],
                'salary': row[3],
                'department_id': row[4],
                'designation': row[5]
            })
        conn.close()
        return jsonify(employees), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/employees/<int:emp_id>', methods=['GET'])
def get_employee(emp_id):
    """Get employee by ID"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, email, salary, department_id, designation FROM employees WHERE id = ?', (emp_id,))
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            return jsonify({'error': 'Employee not found'}), 404
        
        return jsonify({
            'id': row[0],
            'name': row[1],
            'email': row[2],
            'salary': row[3],
            'department_id': row[4],
            'designation': row[5]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/employees/department/<int:dept_id>', methods=['GET'])
def get_employees_by_department(dept_id):
    """Get employees by department ID"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, email, salary, department_id, designation FROM employees WHERE department_id = ?', (dept_id,))
        employees = []
        for row in cursor.fetchall():
            employees.append({
                'id': row[0],
                'name': row[1],
                'email': row[2],
                'salary': row[3],
                'department_id': row[4],
                'designation': row[5]
            })
        conn.close()
        return jsonify(employees), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/employees', methods=['POST'])
def create_employee():
    """Create a new employee"""
    try:
        data = request.json
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO employees (name, email, salary, department_id, designation) VALUES (?, ?, ?, ?, ?)',
            (data['name'], data['email'], data['salary'], data['department_id'], data['designation'])
        )
        conn.commit()
        emp_id = cursor.lastrowid
        conn.close()
        return jsonify({'id': emp_id, 'message': 'Employee created'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/employees/<int:emp_id>', methods=['PUT'])
def update_employee(emp_id):
    """Update an employee"""
    try:
        data = request.json
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            'UPDATE employees SET name=?, email=?, salary=?, department_id=?, designation=? WHERE id=?',
            (data['name'], data['email'], data['salary'], data['department_id'], data['designation'], emp_id)
        )
        conn.commit()
        conn.close()
        return jsonify({'message': 'Employee updated'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/employees/<int:emp_id>', methods=['DELETE'])
def delete_employee(emp_id):
    """Delete an employee"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM employees WHERE id=?', (emp_id,))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Employee deleted'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    init_db()
    print("Employee Service starting on port 5001...")
    app.run(debug=True, host='0.0.0.0', port=5001, use_reloader=False)
