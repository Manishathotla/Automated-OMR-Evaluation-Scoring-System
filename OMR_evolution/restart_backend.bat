@echo off
echo ================================================
echo Restarting OMR Evaluation System Backend
echo ================================================

cd backend

echo Starting backend server...
echo Backend will be available at: http://localhost:8000
echo API documentation at: http://localhost:8000/docs
echo Press Ctrl+C to stop the server

python main.py

pause
