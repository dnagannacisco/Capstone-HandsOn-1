# Microservices Quick Start Guide

## ✅ System Status

All three microservices are currently running and healthy:

- **Employee Service** (Port 5001): ✓ Online
- **Department Service** (Port 5003): ✓ Online  
- **Client Gateway** (Port 5000): ✓ Online

## 🚀 Access Points

### Web Dashboard
- **URL**: http://localhost:5000
- **Features**:
  - Live employee and department data display
  - Combined view showing employees with their department details
  - Auto-refresh every 5 seconds
  - Service health status indicators

### REST APIs

#### Employee Service
```
GET http://localhost:5001/api/employees          # Get all employees
GET http://localhost:5001/api/employees/<id>     # Get specific employee
POST http://localhost:5001/api/employees         # Create employee
PUT http://localhost:5001/api/employees/<id>     # Update employee
DELETE http://localhost:5001/api/employees/<id>  # Delete employee
```

#### Department Service
```
GET http://localhost:5003/api/departments        # Get all departments
GET http://localhost:5003/api/departments/<id>   # Get specific department
POST http://localhost:5003/api/departments       # Create department
PUT http://localhost:5003/api/departments/<id>   # Update department
DELETE http://localhost:5003/api/departments/<id># Delete department
```

#### Client Gateway
```
GET http://localhost:5000/api/employees          # Get all employees (via gateway)
GET http://localhost:5000/api/departments        # Get all departments (via gateway)
GET http://localhost:5000/api/combined           # Get combined employee+department data
GET http://localhost:5000/api/employee/<id>      # Get single employee with dept info
GET http://localhost:5000/health                 # Health check (all services)
```

## 📊 Sample Data

### Employees (5 records)
- John Doe - IT Department, Software Engineer, $50,000
- Jane Smith - IT Department, Senior Engineer, $55,000
- Mike Johnson - HR Department, Project Manager, $45,000
- Sarah Williams - HR Department, HR Coordinator, $48,000
- Tom Brown - Sales Department, Sales Lead, $60,000

### Departments (3 records)
- IT (Information Technology) - Floor 1
- HR (Human Resources) - Floor 2
- Sales (Sales and Marketing) - Floor 3

## 🔧 Test Commands

```bash
# Check if services are running
curl http://localhost:5000/health | json_pp

# Get all employees
curl http://localhost:5001/api/employees | json_pp

# Get all departments
curl http://localhost:5003/api/departments | json_pp

# Get combined data (employees with departments)
curl http://localhost:5000/api/combined | json_pp

# Get specific employee with department
curl http://localhost:5000/api/employee/1 | json_pp
```

## 📁 Project Structure

```
microservice/
├── employee-service/          # Employee microservice
│   ├── main.py               # Flask app + SQLite
│   ├── employee_service.db   # SQLite database
│   ├── requirements.txt       # Dependencies
│   └── venv/                 # Virtual environment
│
├── department-service/        # Department microservice
│   ├── main.py               # Flask app + SQLite
│   ├── department_service.db # SQLite database
│   ├── requirements.txt       # Dependencies
│   └── venv/                 # Virtual environment
│
├── client/                    # Client gateway
│   ├── app.py                # Flask gateway + dashboard
│   ├── requirements.txt       # Dependencies
│   └── venv/                 # Virtual environment
│
├── README.md                 # Full documentation
└── QUICKSTART.md             # This file
```

## 🛑 Stopping Services

To stop all services:

```bash
# Kill all Python processes running microservices
ps aux | grep -E "(employee-service|department-service|client)" | grep python | awk '{print $2}' | xargs kill

# Or individually:
# Kill on specific port
lsof -ti:5000,5001,5003 | xargs kill -9
```

## 🔄 Restarting Services

```bash
# Terminal 1 - Employee Service
cd /Users/dnaganna/Documents/vs/microservice/employee-service
source venv/bin/activate
python main.py

# Terminal 2 - Department Service (port 5003)
cd /Users/dnaganna/Documents/vs/microservice/department-service
source venv/bin/activate
python main.py 5003

# Terminal 3 - Client Gateway
cd /Users/dnaganna/Documents/vs/microservice/client
source venv/bin/activate
python app.py
```

## ⚠️ Important Notes

- **Port 5003**: Department Service uses port 5003 instead of 5002 because port 5002 is often occupied by other system processes (AirPlay Receiver on macOS, etc.)
- **Debug Mode**: All services run in Flask debug mode (auto-reload enabled)
- **Databases**: SQLite databases are created automatically on first run
- **Sample Data**: Initial sample data is inserted once into each database

## 🐛 Troubleshooting

**Services not responding?**
- Check if ports are available: `lsof -i :5000,5001,5003`
- Review service logs in `/tmp/`
- Restart all services

**Port already in use?**
- Find the process: `lsof -i :PORT_NUMBER`
- Kill it: `kill -9 PID`
- Or use a different port

**Database issues?**
- Delete the `.db` files to reset
- Services will recreate them with sample data on next start

---

**Last Updated**: Dec 3, 2026
**Version**: 1.0.0
**Status**: ✅ All Services Running
