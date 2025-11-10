#!/bin/bash
# TOR-TRACE - Start All Services
# BEGINNER NOTE: This script starts the backend, honeypot, and frontend servers

echo "=========================================="
echo "TOR-TRACE - Starting All Services"
echo "=========================================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Error: Virtual environment not found. Please run: python -m venv venv"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if dependencies are installed
if [ ! -f "backend/requirements.txt" ]; then
    echo "Error: backend/requirements.txt not found"
    exit 1
fi

# Start backend in background
echo "Starting backend server..."
cd backend
python main.py > ../logs/backend.log 2>&1 &
BACKEND_PID=$!
cd ..
echo "Backend started (PID: $BACKEND_PID)"

# Start honeypot in background
echo "Starting honeypot server..."
cd honeypot
python app.py > ../logs/honeypot.log 2>&1 &
HONEYPOT_PID=$!
cd ..
echo "Honeypot started (PID: $HONEYPOT_PID)"

# Wait a bit for servers to start
sleep 3

# Start frontend
echo "Starting frontend server..."
cd frontend
npm run dev > ../logs/frontend.log 2>&1 &
FRONTEND_PID=$!
cd ..
echo "Frontend started (PID: $FRONTEND_PID)"

echo "=========================================="
echo "All services started!"
echo "=========================================="
echo "Backend: http://localhost:8000"
echo "Honeypot: http://localhost:5000"
echo "Frontend: http://localhost:3000"
echo "=========================================="
echo ""
echo "Press Ctrl+C to stop all services"
echo "PIDs: Backend=$BACKEND_PID, Honeypot=$HONEYPOT_PID, Frontend=$FRONTEND_PID"
echo ""
echo "To stop manually:"
echo "  kill $BACKEND_PID $HONEYPOT_PID $FRONTEND_PID"

# Wait for user interrupt
trap "echo 'Stopping all services...'; kill $BACKEND_PID $HONEYPOT_PID $FRONTEND_PID 2>/dev/null; exit" INT TERM

wait


