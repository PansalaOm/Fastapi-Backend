"""Application entry point.

Run it with:
    uvicorn app.main:app --reload

Then open http://127.0.0.1:8000/docs for the automatic API documentation.
"""

from fastapi import FastAPI

from app.api.routes import auth, tasks, tickets
from app.db.session import Base, engine

# For the training project this is fine. On a real project, use Alembic
# migrations instead of create_all.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Service Desk API",
    description="Service desk tickets and the reference task API",
    version="1.0.0",
)

app.include_router(auth.router)
app.include_router(tasks.router)
app.include_router(tickets.router)


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}
