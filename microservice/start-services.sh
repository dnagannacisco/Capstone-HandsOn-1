#!/bin/bash

# Start all microservices and API Gateway

echo "🚀 Starting Microservices and API Gateway..."

# Change to microservice directory
cd /Users/dnaganna/Documents/vs/microservice

# Start Employee Service
echo "📦 Starting Employee Service on port 5001..."
cd employee-service
source venv/bin/activate
python app.py > /tmp/employee-service.log 2>&1 &
EMPLOYEE_PID=$!
echo "✓ Employee Service started (PID: $EMPLOYEE_PID)"

# Start Department Service
echo "📦 Starting Department Service on port 5003..."
cd ../department-service
source venv/bin/activate
python app.py > /tmp/department-service.log 2>&1 &
DEPARTMENT_PID=$!
echo "✓ Department Service started (PID: $DEPARTMENT_PID)"

# Start API Gateway
echo "📦 Starting API Gateway on port 8000..."
cd ../api-gateway
source venv/bin/activate
python app.py > /tmp/api-gateway.log 2>&1 &
GATEWAY_PID=$!
echo "✓ API Gateway started (PID: $GATEWAY_PID)"

echo ""
echo "✅ All services started successfully!"
echo ""
echo "Service URLs:"
echo "  - Employee Service: http://localhost:5001"
echo "  - Department Service: http://localhost:5003"
echo "  - API Gateway: http://localhost:8000"
echo "  - Frontend: file:///Users/dnaganna/Documents/vs/microservice/frontend/index.html"
echo ""
echo "Service PIDs (save for stopping later):"
echo "  - Employee Service: $EMPLOYEE_PID"
echo "  - Department Service: $DEPARTMENT_PID"
echo "  - API Gateway: $GATEWAY_PID"
echo ""
echo "View logs:"
echo "  - tail -f /tmp/employee-service.log"
echo "  - tail -f /tmp/department-service.log"
echo "  - tail -f /tmp/api-gateway.log"
echo ""

# Wait for services to start
sleep 2

# Test services
echo "🧪 Testing services..."
echo ""

echo "Testing Employee Service..."
curl -s http://localhost:5001/api/v1/employees || echo "❌ Employee Service not ready"

echo "Testing Department Service..."
curl -s http://localhost:5003/api/v1/departments || echo "❌ Department Service not ready"

echo "Testing API Gateway..."
curl -s http://localhost:8000/api/v1/gateway/health || echo "❌ Gateway not ready"

echo ""
echo "✅ Setup complete! Open the frontend at:"
echo "   file:///Users/dnaganna/Documents/vs/microservice/frontend/index.html"
