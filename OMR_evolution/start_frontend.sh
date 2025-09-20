#!/bin/bash

echo "================================================"
echo "OMR Evaluation System - Frontend Startup"
echo "================================================"

cd frontend

echo "Installing dependencies..."
npm install

if [ $? -ne 0 ]; then
    echo "Error installing dependencies"
    exit 1
fi

echo "Starting development server..."
echo "Frontend will be available at: http://localhost:3000"
echo "Press Ctrl+C to stop the server"

npm run dev
