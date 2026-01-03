#!/bin/bash

# Backend
echo "Starting Flask backend on port 5000..."
cd ~/hackathon-todo
python3 app.py &   # & = background

# Frontend
echo "Starting Frontend server on port 8000..."
cd ~/hackathon-todo/frontend
python3 -m http.server 8000 &

wait

