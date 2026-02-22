from fastapi import FastAPI
from app.api.router import router
from app.core.config import APP_NAME, DEBUG
app = FastAPI(title=APP_NAME, debug=DEBUG)
# Include the API router
app.include_router(router)