from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from db import get_db
from models import User
from security import hash_password

app = FastAPI(title="App Gestante")

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def landing(request: Request):
    return templates.TemplateResponse("landing.html", {"request": request})


@app.get("/onboarding", response_class=HTMLResponse)
async def onboarding_get(request: Request):
    return templates.TemplateResponse("onboarding.html", {"request": request})


@app.post("/onboarding", response_class=HTMLResponse)
async def onboarding_post(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    existing = db.query(User).filter(User.email == email).first()
    if existing is None:
        user = User(name=name, email=email, password_hash=hash_password(password))
        db.add(user)
        db.commit()

    response = RedirectResponse(url="/home", status_code=303)
    return response


@app.get("/home", response_class=HTMLResponse)
async def home(request: Request, db: Session = Depends(get_db)):
    user = db.query(User).order_by(User.created_at.desc()).first()
    user_name = user.name if user else "Gestante"

    context = {
        "request": request,
        "user_name": user_name,
        "gestational_week": 24,
        "edd_date": "17/10/2025",
    }
    return templates.TemplateResponse("home.html", context)


@app.get("/exams", response_class=HTMLResponse)
async def exams_list(request: Request):
    exams = []  # TODO: buscar do banco
    return templates.TemplateResponse("exams.html", {"request": request, "exams": exams})


@app.get("/diary", response_class=HTMLResponse)
async def diary_list(request: Request):
    entries = []  # TODO: buscar do banco
    return templates.TemplateResponse("diary.html", {"request": request, "entries": entries})


@app.get("/media", response_class=HTMLResponse)
async def media_gallery(request: Request):
    media = []  # TODO: buscar do banco
    return templates.TemplateResponse("media.html", {"request": request, "media": media})


@app.get("/contacts", response_class=HTMLResponse)
async def contacts_list(request: Request):
    contacts = []  # TODO: buscar do banco
    return templates.TemplateResponse("contacts.html", {"request": request, "contacts": contacts})


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
