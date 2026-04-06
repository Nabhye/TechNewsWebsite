@echo off
REM Quick start script for Tech News Website

echo.
echo ==================================================
echo    Tech News Website - Quick Start
echo ==================================================
echo.

cd /d "%~dp0"

REM Check if virtual environment exists (optional)
REM if not exist "venv" (
REM     echo Creating virtual environment...
REM     python -m venv venv
REM     call venv\Scripts\activate.bat
REM )

echo.
echo Installing dependencies...
python -m pip install -r requirements.txt -q

echo.
echo Running migrations...
python manage.py migrate

echo.
echo Setting up initial data...
python manage.py shell < populate_feeds.py

echo.
echo Fetching articles from RSS feeds...
python manage.py fetch_feeds

echo.
echo ==================================================
echo    All setup complete!
echo ==================================================
echo.
echo    The website is ready to run.
echo    Start the server with:
echo.
echo    python manage.py runserver
echo.
echo    Then visit: http://localhost:8000
echo.
echo ==================================================
echo.

pause
