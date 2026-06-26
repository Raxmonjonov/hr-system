@echo off
echo ========================================
echo   HR System - Setup
echo ========================================

cd /d %~dp0backend

echo [1/3] Installing Python dependencies...
pip install -r requirements.txt

echo [2/3] Running migrations...
python manage.py migrate

echo [3/3] Creating superuser (optional)...
echo You can skip this step by pressing Ctrl+C
python manage.py createsuperuser

echo.
echo Setup complete! Run start.bat to launch the server.
pause
