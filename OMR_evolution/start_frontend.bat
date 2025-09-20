@echo off
echo ================================================
echo OMR Evaluation System - Frontend Startup
echo ================================================

cd frontend

echo Installing dependencies...
call npm install

if %errorlevel% neq 0 (
    echo Error installing dependencies
    pause
    exit /b 1
)

echo Starting development server...
echo Frontend will be available at: http://localhost:3000
echo Press Ctrl+C to stop the server

call npm run dev

pause
