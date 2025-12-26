#!/bin/bash

echo "Starting Resume Analyzer Backend Server..."
echo ""
echo "Make sure you have:"
echo "1. Activated virtual environment (source venv/bin/activate)"
echo "2. Installed dependencies (pip install -r requirements.txt)"
echo "3. Downloaded NLP models (python -m spacy download en_core_web_sm)"
echo ""
read -p "Press enter to continue..."

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

