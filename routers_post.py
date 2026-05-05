from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Post
from app.auth import get_current_user

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/")
async def index(request: Request, db: Session = Depends(get_db)):
    user_id = request.session.get("user_id")
    current_user = get_current_user(db, user_id)
    posts = db.query(Post).order_by(Post.created_at.desc()).all()
    
    return templates.TemplateResponse(name="index.html", request=request, context={
        "current_user": current_user,
        "posts": posts
    })