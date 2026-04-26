from fastapi import FastAPI
from src.utils.db import Base, engine
from src.tasks.models import TaskModel
from src.tasks.router import task_router
from src.user.router import user_routes


Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI with SQLAlchemy")
app.include_router(task_router)
app.include_router(user_routes)

# @app.get("/")
# def read_root():
#     return {"Hello": "World"} 

# Hi