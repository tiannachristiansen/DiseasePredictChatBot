@echo off
REM Quick start setup script for Disease Predict ChatBot (Windows)

echo 🚀 Disease Predict ChatBot - Quick Start Setup
echo =============================================

REM Check Python version
python --version
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    exit /b 1
)

REM Check if venv exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
) else (
    echo ✓ Virtual environment already exists
)

REM Activate venv
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📚 Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e ".[dev]"

REM Setup environment file
if not exist ".env" (
    echo ⚙️  Setting up environment configuration...
    copy .env.example .env
    echo ⚠️  Don't forget to update .env with your configuration!
) else (
    echo ✓ .env file already exists
)

REM Setup pre-commit hooks
echo 🪝 Setting up pre-commit hooks...
pre-commit install

REM Create necessary directories
if not exist "models" mkdir models
if not exist "logs" mkdir logs
if not exist "data\raw" mkdir data\raw
if not exist "data\processed" mkdir data\processed

echo.
echo ✅ Setup complete!
echo.
echo Next steps:
echo 1. Update .env file with your configuration
echo 2. Start database: docker-compose -f docker/docker-compose.yml up -d
echo 3. Run migrations: alembic upgrade head
echo 4. Start dev server: uvicorn src.api.main:app --reload
echo.
echo 📖 Documentation:
echo   - Development: See DEVELOPMENT.md
echo   - Deployment: See DEPLOYMENT.md
echo   - API Docs: http://localhost:8000/docs
