#!/bin/bash

echo "=== CIR System ==="
echo "Starting Docker Compose build and deployment..."

# Function to run Docker commands with or without sudo
run_docker() {
    if groups $USER | grep -q docker; then
        "$@"
    else
        echo "Docker permission required, using sudo..."
        sudo "$@"
    fi
}

# Stop any existing containers
echo "Stopping existing containers..."
run_docker docker-compose down

# Build the application
echo "Building Docker images..."
run_docker docker-compose build

# Start the services
echo "Starting services..."
run_docker docker-compose up -d

# Wait for services to be ready
echo "Waiting for services to be ready..."
sleep 10

# Check if API is available
echo "Checking API availability..."
max_attempts=20
attempt=1

while [ $attempt -le $max_attempts ]; do
    if curl -s http://localhost:8000/docs > /dev/null 2>&1; then
        echo "API is available at http://localhost:8000"
        echo "API Documentation is available at http://localhost:8000/docs"
        echo "Database is running on localhost:5432"
        echo ""
        echo "=== Services Status ==="
        run_docker docker-compose ps
        echo ""
        echo "=== Setup Complete! ==="
        echo "You can now access:"
        echo "  - API: http://localhost:8000"
        echo "  - Interactive API docs: http://localhost:8000/docs"
        echo "  - PostgreSQL: localhost:5432 (user: cir, password: cir, db: cir)"
        echo ""
        echo "To view logs: docker-compose logs -f"
        echo "To stop services: docker-compose down"
        exit 0
    else
        echo "Attempt $attempt/$max_attempts: API not ready yet, waiting..."
        sleep 5
        ((attempt++))
    fi
done

echo "API failed to start within expected time"
echo "Check logs with: docker-compose logs"
exit 1
