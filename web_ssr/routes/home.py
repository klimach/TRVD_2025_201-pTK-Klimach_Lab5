from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from services.post_service import PostService
from deps import optional_current_user, get_db
from models import User
from ..jinja import templates

router = APIRouter()

@router.get("/", name="home", response_class=HTMLResponse)
async def home(
    request: Request, 
    current_user: User = Depends(optional_current_user), 
    db: Session = Depends(get_db)
    ):
    posts = PostService.get_all_posts(db, 0, 20)
    posts = PostService.attach_flags(db, posts, current_user.id if current_user else None)
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request, 
            "current_user": current_user, 
            "posts": posts
            }
        )