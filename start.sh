#!/bin/bash

# Exit on any error
set -e

echo "Starting FastAPI Blog Application..."

# Initialize database if it doesn't exist
if [ ! -f "/app/blog.db" ]; then
    echo "Initializing database..."
    python init_db.py
else
    echo "Database already exists, skipping initialization..."
fi

# Start the application with Gunicorn for production
echo "Starting application server..."
exec gunicorn main:app \
    --bind 0.0.0.0:8000 \
    --workers 4 \
    --worker-class uvicorn.workers.UvicornWorker \
    --access-logfile - \
    --error-logfile - \
    --log-level info