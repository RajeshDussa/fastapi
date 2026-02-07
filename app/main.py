from fastapi import FastAPI 
from app.database import Base, engine
from app.routers import auth
from app.routers import users
from app.routers import tasks

Base.metadata.create_all(bind=engine)


app = FastAPI(title="Fast API Task Management")

app.include_router(auth.router,prefix="/auth", tags=["Auth"])
# app.include_router(users.router,prefix="/users", tags=["Users"])
# app.include_router(tasks.router,prefix="/tasks", tags=["Tasks"])


# app = FastAPI()
# @app.get("/")
# def greet():
#     return {"Hello": "World"}


              
