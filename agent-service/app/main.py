from fastapi import FastAPI

from app.api.routes import router
from app.core.logging import configure_logging
from app.core.logging import logger
from app.db.models import Base
from app.db.session import engine

configure_logging()

app = FastAPI(title="AI Ops Agent")


@app.on_event("startup")
def startup_event():
    logger.info(
        "starting_ai_ops_agent",
    )

    Base.metadata.create_all(bind=engine)

    logger.info(
        "database_initialized",
    )


app.include_router(router)


@app.get("/")
def healthcheck():
    logger.info(
        "healthcheck_called",
    )
    
    return {"status": "ok"}