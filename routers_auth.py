from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.auth import hash_password, verify_password

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/register")
async def register_page(request: Request):
    return templates.TemplateResponse(name="register.html", request=request)

@router.post("/register")
async def register_submit(request: Request, username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    if db.query(User).filter(User.username == username).first():
        return templates.TemplateResponse(name="register.html", request=request, context={
            "error": "Username already exists"
        })
    
    new_user = User(username=username, hashed_password=hash_password(password))
    db.add(new_user)
    db.commit()
    request.session["user_id"] = new_user.id
    return RedirectResponse("/", status_code=303)

@router.get("/login")
async def login_page(request: Request):
    return templates.TemplateResponse(name="login.html", request=request)

@router.post("/login")
async def login_submit(request: Request, username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == username).first()
    if not user or not verify_password(password, user.hashed_password):
        return templates.TemplateResponse(name="login.html", request=request, context={
            "error": "Invalid credentials"
        })
    
    request.session["user_id"] = user.id
    return RedirectResponse("/", status_code=303)

@router.get("/logout")
async def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/", status_code=303)