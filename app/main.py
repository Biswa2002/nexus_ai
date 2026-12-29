from fastapi import FastAPI

from app.routes import ticket_route
from app.routes.chat import router

app = FastAPI(title="Nexus AI")

app.include_router(router)
app.include_router(ticket_route.router)


@app.get("/")
def home():
    return {
        "message": "Nexus AI is running"
    }