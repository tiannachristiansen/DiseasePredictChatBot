"""FastAPI application entry point"""

import os
from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.api.routes import chat, health, predict

# Application metadata
APP_NAME = "Disease Prediction ChatBot"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "ML-powered chatbot for disease prediction and health recommendations"


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan context manager"""
    # Startup
    print(f"[{datetime.now().isoformat()}] Starting {APP_NAME} v{APP_VERSION}")
    yield
    # Shutdown
    print(f"[{datetime.now().isoformat()}] Shutting down {APP_NAME}")


# Create FastAPI application
from fastapi.openapi.docs import (
    get_redoc_html,
    get_swagger_ui_html,
    get_swagger_ui_oauth2_redirect_html,
)

app = FastAPI(
    title="Disease Prediction ChatBot",
    description="ML-powered chatbot for disease prediction and health recommendations",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url=None,  # Disable ReDoc to avoid CORB issues

)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "http://localhost:3000").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Exception handlers
@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError):
    """Handle validation errors"""
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)},
    )


# Include routers
app.include_router(health.router)
app.include_router(predict.router)
app.include_router(chat.router)


# Root endpoint
@app.get("/", tags=["root"])
async def root():
    """Root endpoint"""
    return {
        "message": f"Welcome to {APP_NAME} API",
        "version": APP_VERSION,
        "docs": "/docs",
        "health": "/health",
    }


# Custom documentation routes to avoid CORB issues
@app.get("/docs", include_in_schema=False)
async def get_swagger_ui():
    """Swagger UI documentation"""
    return get_swagger_ui_html(
        openapi_url="/openapi.json",
        title="API Docs",
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "src.api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
# Custom documentation routes to avoid CORB issues
@app.get("/docs", include_in_schema=False)
async def get_swagger_ui():
    return get_swagger_ui_html(
        openapi_url="/openapi.json",
        title="API Docs",
    )

@app.get("/redoc", include_in_schema=False)
async def get_redoc():
    return get_redoc_html(
        openapi_url="/openapi.json",
        title="API Docs",
    )