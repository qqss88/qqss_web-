#!/bin/bash
# Run script for the Flask application

# Activate virtual environment if it exists, otherwise use UV
if [ -d ".venv" ]; then
    source .venv/bin/activate
    python app.py
else
    uv run python app.py
fi

