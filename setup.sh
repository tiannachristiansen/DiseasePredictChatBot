#!/bin/bash
# Quick start setup script for Disease Predict ChatBot

set -e

echo "🚀 Disease Predict ChatBot - Quick Start Setup"
echo "============================================="

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python version: $python_version"

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
else
    echo "✓ Virtual environment already exists"
fi

# Activate venv
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📚 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
pip install -e ".[dev]"

# Setup environment file
if [ ! -f ".env" ]; then
    echo "⚙️  Setting up environment configuration..."
    cp .env.example .env
    echo "⚠️  Don't forget to update .env with your configuration!"
else
    echo "✓ .env file already exists"
fi

# Setup pre-commit hooks
echo "🪝 Setting up pre-commit hooks..."
pre-commit install

# Create necessary directories
mkdir -p models
mkdir -p logs
mkdir -p data/{raw,processed}

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Update .env file with your configuration"
echo "2. Start database: docker-compose -f docker/docker-compose.yml up -d"
echo "3. Run migrations: alembic upgrade head"
echo "4. Start dev server: uvicorn src.api.main:app --reload"
echo ""
echo "📖 Documentation:"
echo "  - Development: See DEVELOPMENT.md"
echo "  - Deployment: See DEPLOYMENT.md"
echo "  - API Docs: http://localhost:8000/docs"
