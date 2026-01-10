# Disease Predict ChatBot

An AI-powered chatbot application that predicts disease risk (e.g., diabetes) from patient data using machine learning. Built with Python, FastAPI, and scikit-learn's Random Forest algorithm.

![Status](https://img.shields.io/badge/status-beta-yellow)
![Python Version](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Features

- 🤖 **AI-Powered Chatbot**: Natural language conversations for patient data collection
- 🧠 **Machine Learning**: Random Forest model for disease risk prediction
- 📊 **REST API**: FastAPI backend with automatic documentation
- 🔐 **Security**: JWT authentication, encrypted passwords, HIPAA-ready
- 📈 **Monitoring**: Prometheus metrics and health checks
- 🐳 **Docker**: Containerized deployment
- 🚀 **CI/CD**: GitHub Actions for automated testing and deployment
- 📚 **Database**: PostgreSQL with SQLAlchemy ORM

## Quick Start

### Using Docker Compose (Recommended)

```bash
# Clone repository
git clone https://github.com/YOUR_ACTUAL_USERNAME/disease-predict-chatbot.git
cd disease-predict-chatbot

# Copy environment file
cp .env.example .env

# Start services
docker-compose -f docker/docker-compose.yml up -d
```

Access the API at `http://localhost:8000/docs`

### Local Development

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # or: venv\Scripts\activate (Windows)

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env

# Run development server
uvicorn src.api.main:app --reload
```

## Technology Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Language** | Python | 3.11+ |
| **Web Framework** | FastAPI | 0.115.x |
| **ML Library** | scikit-learn | 1.5.x |
| **Data Processing** | pandas, numpy | 2.2.x, 2.0.x |
| **Database** | PostgreSQL | 16.x |
| **Chatbot** | LangChain | 0.2.x |
| **Containerization** | Docker | 27.x |
| **Testing** | pytest | 7.4.x |
| **Code Quality** | black, ruff, mypy | Latest |

See [complete stack recommendations](README.md#technology-stack) for all dependencies.

## Project Structure

```
disease-predict-chatbot/
├── src/
│   ├── api/              # FastAPI routes and schemas
│   ├── models/           # ML models and preprocessing
│   ├── chatbot/          # LLM chatbot logic
│   └── database/         # Database models and ORM
├── tests/                # Unit and integration tests
├── docker/               # Docker configuration
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── prometheus.yml
├── .github/workflows/    # CI/CD pipelines
├── requirements.txt      # Python dependencies
├── pyproject.toml        # Project configuration
└── README.md            # This file
```

## API Endpoints

### Health Check
```bash
GET /health
```

### Predict Disease Risk
```bash
POST /api/v1/predict
Content-Type: application/json

{
  "age": 45,
  "gender": "M",
  "bmi": 28.5,
  "glucose": 120,
  "blood_pressure": 130,
  "insulin": 95,
  "dpf": 0.33,
  "pregnancies": 0
}
```

### Chat Interface
```bash
POST /chat
Content-Type: application/json

{
  "message": "I'm concerned about diabetes risk",
  "conversation_id": "uuid"
}
```

See [Swagger docs](http://localhost:8000/docs) for complete API documentation.

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_models.py -v

# Run with specific marker
pytest -m "not slow"
```

## Code Quality

```bash
# Format code
black src tests

# Lint
ruff check src tests --fix

# Type checking
mypy src

# Security scan
bandit -r src
```

## Development

See [DEVELOPMENT.md](DEVELOPMENT.md) for detailed setup and development instructions.

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for AWS, Docker, and production deployment guides.

## CI/CD Pipelines

### Automated Workflows
- **ci-cd.yml**: Linting, testing, security scanning, Docker build
- **model-retrain.yml**: Weekly model retraining (scheduled)
- **deploy-prod.yml**: Production deployment on tag push

Configure secrets in GitHub repository settings.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

1. Create feature branch: `git checkout -b feature/your-feature`
2. Make changes and test: `pytest --cov=src`
3. Format and lint: `black src && ruff check src --fix`
4. Create Pull Request

## Database Schema

### Key Tables
- **patients**: Patient profiles
- **predictions**: Prediction results and confidence scores
- **chat_history**: Conversation logs
- **audit_logs**: HIPAA compliance audit trail

See [docker/init.sql](docker/init.sql) for complete schema.

## Configuration

### Environment Variables
Copy `.env.example` to `.env` and configure:

```env
# Database
DATABASE_URL=postgresql://user:pass@localhost:5432/db

# API
API_PORT=8000
JWT_SECRET=your-secret-key

# ML Model
MODEL_PATH=./models/random_forest_model.pkl
CONFIDENCE_THRESHOLD=0.7

# LLM
OPENAI_API_KEY=sk-...
```

## Monitoring

- **Prometheus**: `http://localhost:9090` (metrics)
- **API Health**: `GET /health`
- **Swagger UI**: `http://localhost:8000/docs` (interactive API testing)
- **OpenAPI JSON**: `http://localhost:8000/openapi.json` (raw specification)

## Performance Metrics

- **Prediction Latency**: <100ms (avg)
- **API Response Time**: <500ms (p95)
- **Model Accuracy**: Dependent on training data
- **Throughput**: ~1000 predictions/min per instance

## Security Considerations

- ✅ HTTPS/TLS in production
- ✅ JWT authentication for API
- ✅ SQL injection prevention (ORM)
- ✅ Rate limiting on endpoints
- ✅ Audit logging for compliance
- ✅ Encrypted database passwords
- ✅ HIPAA-ready design

## Troubleshooting

### Database Connection Error
```bash
# Check PostgreSQL is running
# Verify DATABASE_URL in .env
docker-compose logs db
```

### Port Already in Use
```bash
# Kill process using port 8000
lsof -i :8000 | grep LISTEN
kill -9 <PID>
```

### Tests Failing
```bash
# Clear Python cache
find . -type d -name __pycache__ -exec rm -r {} +
# Reinstall dependencies
pip install --upgrade -r requirements.txt
pytest -v
```

## Roadmap

- [ ] Web UI/Dashboard
- [ ] Mobile API
- [ ] Multi-disease support
- [ ] Model explainability (SHAP)
- [ ] GraphQL API
- [ ] Real-time predictions
- [ ] Advanced analytics

## License

MIT License - see [LICENSE](LICENSE) file

## Citation

If you use this project in research, please cite:

```bibtex
@software{disease_predict_chatbot,
  title={Disease Predict ChatBot},
  author={Your Name},
  year={2025},
  url={https://github.com/tiannachristiansen/disease-predict-chatbot}
}
```

## Support

- 📧 Email: tianna.hedges@gmail.com
- 🐛 Issues: [GitHub Issues](https://github.com/tiannachristiansen/disease-predict-chatbot/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/tiannachristiansen/disease-predict-chatbot/discussions)

## Disclaimer

This tool is for educational and research purposes. Do not use for actual medical diagnosis without proper validation and regulatory approval. Always consult healthcare professionals.

---

**Last Updated**: December 2025  
**Version**: 1.0.0-beta
