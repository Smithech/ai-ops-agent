from fastapi import FastAPI

from app.db.models import Base
from app.db.seed import seed_database
from app.db.session import SessionLocal
from app.db.session import engine
from app.routes.incidents import router as incidents_router
from app.routes.orders import router as orders_router
from app.routes.tickets import router as tickets_router

app = FastAPI(title="Mock Internal Ops API")


@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    seed_database(db)

    db.close()


app.include_router(orders_router)
app.include_router(tickets_router)
app.include_router(incidents_router)


@app.get("/")
def healthcheck():
    return {"status": "ok"}