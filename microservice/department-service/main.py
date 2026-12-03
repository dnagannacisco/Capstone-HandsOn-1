"""
Department Microservice
Runs on port 5002
"""
import sqlite3
import json
import os
from flask import Flask, jsonify, request

app = Flask(__name__)
DB_PATH = 'department_service.db'

def init_db():
    """Initialize database with schema and sample data"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS departments (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            description TEXT,
            location TEXT
        )
    ''')
    
    # Check if table is empty
    cursor.execute('SELECT COUNT(*) FROM departments')
    if cursor.fetchone()[0] == 0:
        # Insert sample data
        sample_departments = [
            ('IT', 'Information Technology', 'Floor 1'),
            ('HR', 'Human Resources', 'Floor 2'),
            ('Sales', 'Sales and Marketing', 'Floor 3'),
        ]
        cursor.executemany(
            'INSERT INTO departments (name, description, location) VALUES (?, ?, ?)',
            sample_departments
        )
        print("Sample department data inserted")
    
    conn.commit()
    conn.close()

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'department-service'}), 200

@app.route('/api/departments', methods=['GET'])
def get_all_departments():
    """Get all departments"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, description, location FROM departments')
        departments = []
        for row in cursor.fetchall():
            departments.append({
                'id': row[0],
                'name': row[1],
                'description': row[2],
                'location': row[3]
            })
        conn.close()
        return jsonify(departments), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/departments/<int:dept_id>', methods=['GET'])
def get_department(dept_id):
    """Get department by ID"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, description, location FROM departments WHERE id = ?', (dept_id,))
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            return jsonify({'error': 'Department not found'}), 404
        
        return jsonify({
            'id': row[0],
            'name': row[1],
            'description': row[2],
            'location': row[3]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/departments', methods=['POST'])
def create_department():
    """Create a new department"""
    try:
        data = request.json
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO departments (name, description, location) VALUES (?, ?, ?)',
            (data['name'], data.get('description'), data.get('location'))
        )
        conn.commit()
        dept_id = cursor.lastrowid
        conn.close()
        return jsonify({'id': dept_id, 'message': 'Department created'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/departments/<int:dept_id>', methods=['PUT'])
def update_department(dept_id):
    """Update a department"""
    try:
        data = request.json
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            'UPDATE departments SET name=?, description=?, location=? WHERE id=?',
            (data['name'], data.get('description'), data.get('location'), dept_id)
        )
        conn.commit()
        conn.close()
        return jsonify({'message': 'Department updated'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/departments/<int:dept_id>', methods=['DELETE'])
def delete_department(dept_id):
    """Delete a department"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM departments WHERE id=?', (dept_id,))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Department deleted'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    import sys
    init_db()
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5002
    print(f"Department Service starting on port {port}...")
    app.run(debug=True, host='0.0.0.0', port=port, use_reloader=False)
