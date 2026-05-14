from fastapi import FastAPI

from app.api.routes import router
from app.db.models import Base
from app.db.session import engine

app = FastAPI(title="AI Ops Agent")


@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)


app.include_router(router)


@app.get("/")
def healthcheck():
    return {"status": "ok"}