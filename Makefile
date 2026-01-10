.PHONY: help install install-dev test test-cov lint format type-check security clean docker-build docker-up docker-down db-migrate db-seed run docs

help:
	@echo "Disease Predict ChatBot - Available Commands"
	@echo "============================================"
	@echo "Setup & Installation:"
	@echo "  make install          - Install production dependencies"
	@echo "  make install-dev      - Install development dependencies"
	@echo ""
	@echo "Development:"
	@echo "  make run              - Start development server"
	@echo "  make test             - Run tests"
	@echo "  make test-cov         - Run tests with coverage report"
	@echo "  make lint             - Run all linting checks"
	@echo "  make format           - Format code with black"
	@echo "  make type-check       - Run mypy type checking"
	@echo "  make security         - Run security scan with bandit"
	@echo "  make clean            - Clean up temporary files"
	@echo ""
	@echo "Database:"
	@echo "  make db-migrate       - Run database migrations"
	@echo "  make db-seed          - Seed database with sample data"
	@echo ""
	@echo "Docker:"
	@echo "  make docker-build     - Build Docker image"
	@echo "  make docker-up        - Start services with docker-compose"
	@echo "  make docker-down      - Stop docker-compose services"
	@echo "  make docker-logs      - View docker-compose logs"
	@echo ""
	@echo "Documentation:"
	@echo "  make docs             - Generate documentation"

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt
	pip install -e ".[dev]"
	pre-commit install

run:
	uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000

test:
	pytest

test-cov:
	pytest --cov=src --cov-report=html --cov-report=term-missing
	@echo "Coverage report generated in htmlcov/index.html"

lint: format type-check security
	@echo "✅ All linting checks passed"

format:
	@echo "Formatting with black..."
	black src tests
	@echo "Sorting imports with ruff..."
	ruff check src tests --fix

type-check:
	@echo "Running type checking..."
	mypy src

security:
	@echo "Running security scan..."
	bandit -r src

clean:
	@echo "Cleaning up temporary files..."
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf build dist htmlcov .coverage
	@echo "✅ Cleanup complete"

db-migrate:
	alembic upgrade head

db-seed:
	python scripts/seed_database.py

docker-build:
	docker build -f docker/Dockerfile -t disease-predict-chatbot:latest .
	@echo "✅ Docker image built successfully"

docker-up:
	docker-compose -f docker/docker-compose.yml up -d
	@echo "✅ Services started"
	@echo "API: http://localhost:8000"
	@echo "Prometheus: http://localhost:9090"

docker-down:
	docker-compose -f docker/docker-compose.yml down

docker-logs:
	docker-compose -f docker/docker-compose.yml logs -f

docs:
	@echo "API documentation available at: http://localhost:8000/docs"
	@echo "ReDoc: http://localhost:8000/redoc"

.DEFAULT_GOAL := help
