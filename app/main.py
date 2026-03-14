from fastapi import FastAPI
from .database import Base, engine
from .api.routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bank Workflow Decision System")

app.include_router(router)


@app.get("/")
def home():
    return {"message": "Bank Workflow System Running"}