# Financial Report Agentic AI - Makefile

.PHONY: help setup install test run clean docker-build docker-run

# Default target
help:
	@echo "Financial Report Agentic AI - Available Commands:"
	@echo ""
	@echo "Setup Commands:"
	@echo "  setup          - Setup virtual environment and install dependencies"
	@echo "  install        - Install Python dependencies"
	@echo ""
	@echo "Development Commands:"
	@echo "  run            - Run the financial report generator"
	@echo "  test           - Run tests"
	@echo "  lint           - Run code linting"
	@echo "  format         - Format code with black"
	@echo ""
	@echo "Docker Commands:"
	@echo "  docker-build   - Build Docker image"
	@echo "  docker-run     - Run with Docker Compose"
	@echo "  docker-stop    - Stop Docker containers"
	@echo ""
	@echo "Utility Commands:"
	@echo "  clean          - Clean up temporary files"
	@echo "  init-db        - Initialize database with sample data"

# Setup virtual environment
setup:
	@echo "Setting up virtual environment..."
	python -m venv venv
	@echo "Virtual environment created. Activate with:"
	@echo "  Windows: venv\\Scripts\\activate"
	@echo "  Linux/Mac: source venv/bin/activate"

# Install dependencies
install:
	@echo "Installing dependencies..."
	pip install --upgrade pip
	pip install -r requirements.txt
	@echo "Dependencies installed successfully!"

# Run the application
run:
	@echo "Running Financial Report Generator..."
	python src/main.py

# Run tests
test:
	@echo "Running tests..."
	pytest tests/ -v

# Run linting
lint:
	@echo "Running code linting..."
	flake8 src/ tests/
	@echo "Linting completed!"

# Format code
format:
	@echo "Formatting code..."
	black src/ tests/
	@echo "Code formatting completed!"

# Build Docker image
docker-build:
	@echo "Building Docker image..."
	docker build -t financial-report-ai .

# Run with Docker Compose
docker-run:
	@echo "Starting services with Docker Compose..."
	docker-compose up --build

# Stop Docker containers
docker-stop:
	@echo "Stopping Docker containers..."
	docker-compose down

# Initialize database
init-db:
	@echo "Initializing database with sample data..."
	@echo "Make sure PostgreSQL is running and update your .env file"
	@echo "Then run: python scripts/init_database.py"

# Clean up temporary files
clean:
	@echo "Cleaning up temporary files..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf build/
	rm -rf dist/
	rm -rf .pytest_cache/
	rm -rf .coverage
	@echo "Cleanup completed!"

# Development setup (full setup for new developers)
dev-setup: setup install
	@echo "Development setup completed!"
	@echo "Next steps:"
	@echo "1. Copy env.example to .env and update with your API keys"
	@echo "2. Run 'make init-db' to initialize the database"
	@echo "3. Run 'make run' to start the application"

# Production setup
prod-setup: install
	@echo "Production setup completed!"
	@echo "Make sure to:"
	@echo "1. Set up proper environment variables"
	@echo "2. Configure database connections"
	@echo "3. Set up monitoring and logging"
