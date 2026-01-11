#!/bin/bash

echo "========================================="
echo "Supply Chain Blockchain Tracker Setup"
echo "========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

echo "✓ Python 3 found"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install Flask Werkzeug --break-system-packages 2>/dev/null || pip install Flask Werkzeug
echo ""

echo "✓ Dependencies installed"
echo ""

# Check if database exists
if [ -f "database.db" ]; then
    echo "⚠ Database already exists. Keeping existing data."
else
    echo "✓ Database will be created on first run"
fi
echo ""

echo "========================================="
echo "Setup Complete!"
echo "========================================="
echo ""
echo "To start the application, run:"
echo "  python app.py"
echo ""
echo "Then open your browser to:"
echo "  http://localhost:5000"
echo ""
echo "First time? Register at:"
echo "  http://localhost:5000/register"
echo ""