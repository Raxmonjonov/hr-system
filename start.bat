@echo off
echo ========================================
echo   HR System - Starting Backend Server
echo ========================================
cd /d %~dp0backend
echo Server running at: http://127.0.0.1:8000
echo Open frontend/index.html in your browser
echo Press Ctrl+C to stop
echo ----------------------------------------
python manage.py runserver
