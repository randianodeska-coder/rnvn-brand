from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn
import os

app = FastAPI(title="RNVN Portfolio")

# Set up static files and templates
base_dir = os.path.dirname(os.path.abspath(__file__))

# Ensure directories exist
os.makedirs(os.path.join(base_dir, "static/css"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "static/js"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "static/images"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "templates"), exist_ok=True)

app.mount("/static", StaticFiles(directory=os.path.join(base_dir, "static")), name="static")
templates = Jinja2Templates(directory=os.path.join(base_dir, "templates"))

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
