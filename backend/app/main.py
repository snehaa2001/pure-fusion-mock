from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
from .database import engine, Base
from .routers import auth, volumes

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Pure Fusion Storage Portal API",
    description="Self-service storage provisioning portal using Pure Fusion API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(volumes.router)

@app.get("/")
def root():
    return {"message": "Pure Fusion Storage Portal API", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

logger.info("Pure Fusion Storage Portal API started")
