from fastapi import APIRouter
from app.services.hello_service import get_greeting
from app.models.hello_model import HelloModel
router = APIRouter()
@router.get("/hello/{name}", response_model=HelloModel)
def root(name:str):
    greeting = get_greeting(name)
    return HelloModel(message=greeting)
@router.get("/health")
def health():
    return {"status": "ok"}