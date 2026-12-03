# Microservices Architecture - Employee Management System

A simple demonstration of microservices architecture with 2 independent services:
- **Employee Service** (Port 5001) - Manages employee data
- **Department Service** (Port 5002) - Manages department data
- **Client Gateway** (Port 5000) - Accesses both services and displays combined data

## Architecture

```
┌─────────────────────────────────────┐
│      Client Gateway (Port 5000)     │
│    - Microservices Dashboard        │
│    - Combined View                  │
└──────┬──────────────────┬───────────┘
       │                  │
       ▼                  ▼
   ┌──────────────┐   ┌──────────────┐
   │ Employee     │   │ Department   │
   │ Service      │   │ Service      │
   │ (Port 5001)  │   │ (Port 5003)  │
   └──────┬───────┘   └──────┬───────┘
          │                  │
          ▼                  ▼
   ┌──────────────┐   ┌──────────────┐
   │ SQLite DB    │   │ SQLite DB    │
   │ (employees)  │   │ (departments)│
   └──────────────┘   └──────────────┘
```

## Project Structure

```
microservice/
├── employee-service/
│   ├── main.py                  # Flask app
│   ├── requirements.txt
│   └── src/
│       ├── models/__init__.py   # Employee model
│       └── routes/__init__.py   # Employee routes
├── department-service/
│   ├── main.py                  # Flask app
│   ├── requirements.txt
│   └── src/
│       ├── models/__init__.py   # Department model
│       └── routes/__init__.py   # Department routes
├── client/
│   ├── app.py                   # Gateway app
│   ├── requirements.txt
└── README.md
```

## Features

### Employee Service
- GET /api/employees - Get all employees
- GET /api/employees/<id> - Get specific employee
- GET /api/employees/department/<dept_id> - Get employees by department
- POST /api/employees - Create employee
- PUT /api/employees/<id> - Update employee
- DELETE /api/employees/<id> - Delete employee

### Department Service
- GET /api/departments - Get all departments
- GET /api/departments/<id> - Get specific department
- POST /api/departments - Create department
- PUT /api/departments/<id> - Update department
- DELETE /api/departments/<id> - Delete department

### Client Gateway
- Dashboard UI showing both services
- Combined view: Employees with their department information
- Real-time data refresh every 5 seconds
- Health check endpoint

## Setup & Run

### 1. Create Virtual Environments

```bash
# Employee Service
cd employee-service
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Department Service
cd ../department-service
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Client
cd ../client
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Start All Services (in separate terminals)

**Terminal 1 - Employee Service:**
```bash
cd /Users/dnaganna/Documents/vs/microservice/employee-service
source venv/bin/activate
python main.py
```

**Terminal 2 - Department Service:**
```bash
cd /Users/dnaganna/Documents/vs/microservice/department-service
source venv/bin/activate
python main.py
```

**Terminal 3 - Client Gateway:**
```bash
cd /Users/dnaganna/Documents/vs/microservice/client
source venv/bin/activate
python app.py
```

### 3. Access the Application

- **Dashboard**: http://localhost:5000
- **Employee Service API**: http://localhost:5001
- **Department Service API**: http://localhost:5003

## Sample Data

### Employees
- John Doe (Dept 1 - IT, Software Engineer, $50,000)
- Jane Smith (Dept 1 - IT, Senior Engineer, $55,000)
- Mike Johnson (Dept 2 - HR, Project Manager, $45,000)
- Sarah Williams (Dept 2 - HR, Coordinator, $48,000)
- Tom Brown (Dept 3 - Sales, Sales Lead, $60,000)

### Departments
- IT (Floor 1) - Information Technology
- HR (Floor 2) - Human Resources
- Sales (Floor 3) - Sales and Marketing

## API Examples

### Get All Employees
```bash
curl http://localhost:5001/api/employees
```

### Get All Departments
```bash
curl http://localhost:5003/api/departments
```

### Get Combined Data (via Gateway)
```bash
curl http://localhost:5000/api/combined
```

### Get Employee with Department Info
```bash
curl http://localhost:5000/api/employee/1
```

### Health Check
```bash
curl http://localhost:5000/health
```

## Key Concepts Demonstrated

1. **Service Independence**: Each microservice has its own database and business logic
2. **Service Communication**: Client communicates with services via HTTP REST APIs
3. **Data Aggregation**: Client combines data from multiple services
4. **Error Handling**: Graceful error handling across services
5. **Scalability**: Each service can be scaled independently

## Technologies Used

- **Framework**: Flask
- **Database**: SQLite
- **HTTP Client**: Python requests
- **Frontend**: HTML/CSS/JavaScript (embedded in Flask)

## Notes

- Each service uses its own SQLite database
- Services are loosely coupled and can operate independently
- The client acts as a gateway/orchestrator
- Data relationships are managed at the client level
- Real-time refresh every 5 seconds in the dashboard
- **Port Note**: Department Service runs on port 5003 by default (port 5002 may be occupied by other processes like AirPlay Receiver on macOS). To use port 5002, update the port parameter when starting the department service or use the alternative port in the client configuration.

## Running Services with Custom Ports

You can override the default ports by passing port numbers as arguments:

```bash
# Employee Service on custom port
cd employee-service && source venv/bin/activate && python main.py 5001

# Department Service on custom port
cd department-service && source venv/bin/activate && python main.py 5002

# Client on custom port
cd client && source venv/bin/activate && python app.py --port 5000
```

Then update the client's `DEPARTMENT_SERVICE_URL` and `EMPLOYEE_SERVICE_URL` environment variables accordingly.

---

**Author**: Created as a microservices demonstration project
**Version**: 1.0.0
