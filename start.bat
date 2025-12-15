@echo off
echo ========================================================================
echo              MENU ENGINEERING BACKEND - Quick Start
echo ========================================================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if requirements are installed
if not exist "venv\.requirements_installed" (
    echo Installing dependencies...
    pip install -r requirements.txt
    type nul > venv\.requirements_installed
    echo Dependencies installed
    echo.
)

REM Check if .env exists
if not exist ".env" (
    echo Creating .env file...
    copy .env.example .env
    echo .env file created
    echo.
    echo IMPORTANT: Edit .env file with your database credentials!
    echo Required: DATABASE_URL, JWT_SECRET_KEY, SUPABASE_URL
    echo.
    pause
)

REM Check if database is initialized
if not exist "data\local.db" (
    echo Initializing database...
    python init_db.py
    echo.
)

echo Starting server...
echo.
echo ========================================================================
echo  Server will start on: http://localhost:8000
echo  API Documentation: http://localhost:8000/docs
echo  Press Ctrl+C to stop
echo ========================================================================
echo.

uvicorn app.main:app --reload --port 8000
