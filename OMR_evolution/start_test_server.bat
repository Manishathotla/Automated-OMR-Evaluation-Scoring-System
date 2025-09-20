@echo off
echo Starting OMR Test Server...
echo.
cd /d "%~dp0"
python test_server.py
pause
