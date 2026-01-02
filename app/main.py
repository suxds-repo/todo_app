from fastapi import FastAPI
from starlette.responses import HTMLResponse
from starlette.staticfiles import StaticFiles

from .database import engine, Base
from .api import routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ToDo App")

app.include_router(routes.router)

app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/")
def landing():
    with open("app/static/register.html") as f:
        html_content = f.read()
    return HTMLResponse(content=html_content)
