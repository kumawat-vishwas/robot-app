# app/main.py
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.database import Base, engine
from app.routers import robots, logs

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Robot Management API",
    description="Simple REST API for robots, statuses, logs, and vision results.",
    version="1.0.0",
)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    # In real-world projects you'd log this in detail
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error", "details": str(exc)},
    )


app.include_router(robots.router)
app.include_router(logs.router)


@app.get("/", tags=["health"])
async def health_check():
    return {"status": "ok", "message": "Robot API is running"}
