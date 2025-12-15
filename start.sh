#!/bin/bash

echo "╔═══════════════════════════════════════════════════════════════════════╗"
echo "║                 MENU ENGINEERING BACKEND                              ║"
echo "║                  Quick Start Script                                   ║"
echo "╚═══════════════════════════════════════════════════════════════════════╝"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
    echo ""
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Check if requirements are installed
if [ ! -f "venv/.requirements_installed" ]; then
    echo "📥 Installing dependencies..."
    pip install -r requirements.txt
    touch venv/.requirements_installed
    echo "✓ Dependencies installed"
    echo ""
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "⚙️  Creating .env file..."
    cp .env.example .env
    echo "✓ .env file created"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env file with your database credentials!"
    echo "   Required: DATABASE_URL, JWT_SECRET_KEY, SUPABASE_URL"
    echo ""
    read -p "Press Enter to continue or Ctrl+C to exit and edit .env..."
fi

# Check if database is initialized
if [ ! -f "data/local.db" ]; then
    echo "🗄️  Initializing database..."
    python init_db.py
    echo ""
fi

echo "🚀 Starting server..."
echo ""
echo "╔═══════════════════════════════════════════════════════════════════════╗"
echo "║  Server will start on: http://localhost:8000                          ║"
echo "║  API Documentation: http://localhost:8000/docs                        ║"
echo "║  Press Ctrl+C to stop                                                 ║"
echo "╚═══════════════════════════════════════════════════════════════════════╝"
echo ""

uvicorn app.main:app --reload --port 8000
