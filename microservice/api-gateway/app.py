"""
Simple API Gateway
Routes requests to Employee and Department microservices
"""
import os
import requests
from flask import Flask, request, jsonify
from datetime import datetime
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Service URLs configuration
EMPLOYEE_SERVICE_URL = os.getenv('EMPLOYEE_SERVICE_URL', 'http://localhost:5001')
DEPARTMENT_SERVICE_URL = os.getenv('DEPARTMENT_SERVICE_URL', 'http://localhost:5003')

# API Gateway configuration
API_VERSION = "1.0.0"
GATEWAY_PORT = int(os.getenv('GATEWAY_PORT', 8000))


class ServiceClient:
    """HTTP client wrapper for microservices"""
    
    def __init__(self, base_url: str, timeout=10):
        self.base_url = base_url
        self.timeout = timeout
    
    def get(self, endpoint: str):
        """GET request to microservice"""
        try:
            response = requests.get(f"{self.base_url}{endpoint}", timeout=self.timeout)
            return response.status_code, response.json() if response.text else {}
        except requests.Timeout:
            return 504, {"error": "Service timeout"}
        except Exception as e:
            logger.error(f"GET {endpoint} failed: {str(e)}")
            return 500, {"error": str(e)}
    
    def post(self, endpoint: str, data: dict):
        """POST request to microservice"""
        try:
            response = requests.post(f"{self.base_url}{endpoint}", json=data, timeout=self.timeout)
            return response.status_code, response.json() if response.text else {}
        except requests.Timeout:
            return 504, {"error": "Service timeout"}
        except Exception as e:
            logger.error(f"POST {endpoint} failed: {str(e)}")
            return 500, {"error": str(e)}
    
    def put(self, endpoint: str, data: dict):
        """PUT request to microservice"""
        try:
            response = requests.put(f"{self.base_url}{endpoint}", json=data, timeout=self.timeout)
            return response.status_code, response.json() if response.text else {}
        except requests.Timeout:
            return 504, {"error": "Service timeout"}
        except Exception as e:
            logger.error(f"PUT {endpoint} failed: {str(e)}")
            return 500, {"error": str(e)}
    
    def delete(self, endpoint: str):
        """DELETE request to microservice"""
        try:
            response = requests.delete(f"{self.base_url}{endpoint}", timeout=self.timeout)
            return response.status_code, response.json() if response.text else {}
        except requests.Timeout:
            return 504, {"error": "Service timeout"}
        except Exception as e:
            logger.error(f"DELETE {endpoint} failed: {str(e)}")
            return 500, {"error": str(e)}


# Initialize service clients
employee_client = ServiceClient(EMPLOYEE_SERVICE_URL)
department_client = ServiceClient(DEPARTMENT_SERVICE_URL)


# ============================================================================
# GATEWAY HEALTH & INFO ENDPOINTS
# ============================================================================

@app.route('/api/v1/gateway/health', methods=['GET'])
def gateway_health():
    """Gateway health check"""
    try:
        emp_status_code, emp_status = employee_client.get('/health')
        dept_status_code, dept_status = department_client.get('/health')
        
        return jsonify({
            'gateway': 'healthy',
            'timestamp': datetime.now().isoformat(),
            'api_version': API_VERSION,
            'services': {
                'employee': 'healthy' if emp_status_code == 200 else 'unhealthy',
                'department': 'healthy' if dept_status_code == 200 else 'unhealthy'
            }
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/v1/gateway/info', methods=['GET'])
def gateway_info():
    """Gateway information"""
    return jsonify({
        'name': 'Microservices API Gateway',
        'version': API_VERSION,
        'timestamp': datetime.now().isoformat(),
        'services': {
            'employee': EMPLOYEE_SERVICE_URL,
            'department': DEPARTMENT_SERVICE_URL
        }
    }), 200


# ============================================================================
# EMPLOYEE SERVICE ENDPOINTS
# ============================================================================

@app.route('/api/v1/employees', methods=['GET'])
def get_employees():
    """Get all employees"""
    status_code, data = employee_client.get('/api/employees')
    return jsonify(data), status_code


@app.route('/api/v1/employees/<int:emp_id>', methods=['GET'])
def get_employee(emp_id):
    """Get employee by ID"""
    status_code, data = employee_client.get(f'/api/employees/{emp_id}')
    return jsonify(data), status_code


@app.route('/api/v1/employees', methods=['POST'])
def create_employee():
    """Create a new employee"""
    data = request.get_json()
    
    # Map frontend field names to service field names
    employee_data = {
        'name': data.get('name'),
        'email': data.get('email', f"{data.get('name', 'emp')}@example.com"),
        'salary': data.get('salary'),
        'department_id': data.get('department_id', 1),
        'designation': data.get('designation')
    }
    
    status_code, response_data = employee_client.post('/api/employees', employee_data)
    return jsonify(response_data), status_code


@app.route('/api/v1/employees/<int:emp_id>', methods=['PUT'])
def update_employee(emp_id):
    """Update an employee"""
    data = request.get_json()
    
    employee_data = {
        'name': data.get('name'),
        'email': data.get('email', f"{data.get('name', 'emp')}@example.com"),
        'salary': data.get('salary'),
        'department_id': data.get('department_id', 1),
        'designation': data.get('designation')
    }
    
    status_code, response_data = employee_client.put(f'/api/employees/{emp_id}', employee_data)
    return jsonify(response_data), status_code


@app.route('/api/v1/employees/<int:emp_id>', methods=['DELETE'])
def delete_employee(emp_id):
    """Delete an employee"""
    status_code, data = employee_client.delete(f'/api/employees/{emp_id}')
    return jsonify(data), status_code


@app.route('/api/v1/employees/department/<int:dept_id>', methods=['GET'])
def get_employees_by_department(dept_id):
    """Get employees by department"""
    status_code, data = employee_client.get(f'/api/employees/department/{dept_id}')
    return jsonify(data), status_code


# ============================================================================
# DEPARTMENT SERVICE ENDPOINTS
# ============================================================================

@app.route('/api/v1/departments', methods=['GET'])
def get_departments():
    """Get all departments"""
    status_code, data = department_client.get('/api/departments')
    return jsonify(data), status_code


@app.route('/api/v1/departments/<int:dept_id>', methods=['GET'])
def get_department(dept_id):
    """Get department by ID"""
    status_code, data = department_client.get(f'/api/departments/{dept_id}')
    return jsonify(data), status_code


@app.route('/api/v1/departments', methods=['POST'])
def create_department():
    """Create a new department"""
    data = request.get_json()
    
    dept_data = {
        'name': data.get('name')
    }
    
    status_code, response_data = department_client.post('/api/departments', dept_data)
    return jsonify(response_data), status_code


@app.route('/api/v1/departments/<int:dept_id>', methods=['PUT'])
def update_department(dept_id):
    """Update a department"""
    data = request.get_json()
    
    dept_data = {
        'name': data.get('name')
    }
    
    status_code, response_data = department_client.put(f'/api/departments/{dept_id}', dept_data)
    return jsonify(response_data), status_code


@app.route('/api/v1/departments/<int:dept_id>', methods=['DELETE'])
def delete_department(dept_id):
    """Delete a department"""
    status_code, data = department_client.delete(f'/api/departments/{dept_id}')
    return jsonify(data), status_code


# ============================================================================
# AGGREGATION ENDPOINTS (combined views)
# ============================================================================

@app.route('/api/v1/combined', methods=['GET'])
def get_combined_view():
    """Get combined view of employees with department details"""
    emp_status, employees = employee_client.get('/api/employees')
    dept_status, departments = department_client.get('/api/departments')
    
    if emp_status == 200 and dept_status == 200:
        return jsonify({
            'employees': employees if isinstance(employees, list) else [],
            'departments': departments if isinstance(departments, list) else [],
            'timestamp': datetime.now().isoformat()
        }), 200
    
    return jsonify({'error': 'Failed to fetch combined data'}), 500


@app.route('/api/v1/stats', methods=['GET'])
def get_stats():
    """Get statistics"""
    emp_status, employees = employee_client.get('/api/employees')
    dept_status, departments = department_client.get('/api/departments')
    
    emp_count = len(employees) if emp_status == 200 and isinstance(employees, list) else 0
    dept_count = len(departments) if dept_status == 200 and isinstance(departments, list) else 0
    
    return jsonify({
        'total_employees': emp_count,
        'total_departments': dept_count,
        'timestamp': datetime.now().isoformat()
    }), 200


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    logger.info(f"Starting API Gateway on port {GATEWAY_PORT}")
    logger.info(f"Employee Service: {EMPLOYEE_SERVICE_URL}")
    logger.info(f"Department Service: {DEPARTMENT_SERVICE_URL}")
    app.run(host='0.0.0.0', port=GATEWAY_PORT, debug=False)
