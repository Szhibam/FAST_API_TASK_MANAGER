from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from src.tasks import controllers
from src.user.dtos import UserSchema
from src.utils.db import get_db

user_routes = APIRouter(prefix="/user")

@user_routes.post("/resister", status_code = status.HTTP_201_CREATED)
def register(body: UserSchema, db: Session = Depends()):
    return controllers.register(body, db)