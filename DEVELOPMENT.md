# Development Guide

## Local Setup

### Prerequisites
- Python 3.11 or 3.12
- PostgreSQL 16
- Git
- Docker & Docker Compose (optional)

### Installation Steps

1. **Clone the repository**
```bash
git clone https://github.com/tiannachristiansen/disease-predict-chatbot.git
cd disease-predict-chatbot
```
2. **Create virtual environment**
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
pip install -e ".[dev]"
```
**Note**: Database migrations require alembic configuration. 
For the MVP version, you can skip migrations and use:
```
python
from src.database.connection import init_db
init_db()
```
4. **Set up environment variables**
```
**Note**: For the MVP version, you may not need all these variables yet. 
Start with just:
- DATABASE_URL
- OPENAI_API_KEY (if implementing LangChain chatbot)
- JWT_SECRET (for future authentication)
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Set up pre-commit hooks**
```bash
pre-commit install
```
6. **Run database migrations**
```bash
alembic upgrade head
```

7. **Start development server**
```bash
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

## Optional: Docker Setup

> **Note**: Docker is optional for local development. You can run the API directly with uvicorn using `uvicorn src.api.main:app --reload` (see Installation Steps above). Docker is primarily useful for containerization, testing in isolation, and production deployment.

### Using Docker Compose
```bash
docker compose -f docker/docker-compose.yml up -d
```

This starts:
- PostgreSQL database on port 5432
- FastAPI application on port 8000
- Prometheus metrics on port 9090

### Manual Docker Build
```bash
docker build -f docker/Dockerfile -t disease-predict-chatbot:latest .
docker run -p 8000:8000 --env-file .env disease-predict-chatbot:latest
```

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_models.py

# Run with markers
pytest -m "not slow"
```

## Code Quality

```bash
# Format code
black src tests

# Lint code
ruff check src tests --fix

# Type checking
mypy src

# Security scanning
bandit -r src
```

## Database Management

### Run migrations
```bash
alembic upgrade head
```

### Create new migration
```bash
alembic revision --autogenerate -m "Description of changes"
```

### Rollback
```bash
alembic downgrade -1
```

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs

## Project Structure

```
src/
├── api/
│   ├── main.py          # FastAPI app initialization
│   ├── routes/
│   │   ├── health.py
│   │   ├── predict.py
│   │   └── chat.py
│   └── schemas.py       # Pydantic models
├── models/
│   ├── random_forest_model.py
│   └── preprocessing.py
├── chatbot/
│   ├── chain.py
│   └── prompts.py
└── database/
    ├── models.py
    └── connection.py
tests/
├── test_models.py
├── test_api.py
└── test_chatbot.py
```

## Troubleshooting

### Database connection issues
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env file
- Verify credentials in .env.example

### Missing dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Port already in use
```bash
# Find process using port 8000
lsof -i :8000

# Kill process
kill -9 <PID>
```
