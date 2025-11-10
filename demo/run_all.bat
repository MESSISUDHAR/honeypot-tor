@echo off
REM TOR-TRACE - Start All Services (Windows)
REM BEGINNER NOTE: This script starts the backend, honeypot, and frontend servers

echo ==========================================
echo TOR-TRACE - Starting All Services
echo ==========================================

REM Check if virtual environment exists
if not exist "venv" (
    echo Error: Virtual environment not found. Please run: python -m venv venv
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Create logs directory
if not exist "logs" mkdir logs

REM Start backend in new window
echo Starting backend server...
start "TOR-TRACE Backend" cmd /k "cd backend && python main.py"

REM Wait a bit for backend to start
timeout /t 3 /nobreak > nul

REM Start honeypot in new window
echo Starting honeypot server...
start "TOR-TRACE Honeypot" cmd /k "cd honeypot && python app.py"

REM Wait a bit for honeypot to start
timeout /t 3 /nobreak > nul

REM Start frontend in new window
echo Starting frontend server...
start "TOR-TRACE Frontend" cmd /k "cd frontend && npm run dev"

echo ==========================================
echo All services started!
echo ==========================================
echo Backend: http://localhost:8000
echo Honeypot: http://localhost:5000
echo Frontend: http://localhost:3000
echo ==========================================
echo.
echo Close the command windows to stop the services
pause


