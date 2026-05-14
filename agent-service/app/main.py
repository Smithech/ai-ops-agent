from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(title="AI Ops Agent")

app.include_router(router)


@app.get("/")
def healthcheck():
    return {"status": "ok"}