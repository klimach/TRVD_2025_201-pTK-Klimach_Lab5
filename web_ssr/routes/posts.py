from fastapi import APIRouter, Depends, HTTPException, Request, Form, File, UploadFile, status
from fastapi.responses import RedirectResponse, HTMLResponse
from services.comment_service import CommentService
from schemas.schemas import PostCreate, CommentCreate
from sqlalchemy.orm import Session
from services import PostService
from typing import Optional
from datetime import datetime
from deps import optional_current_user, get_db
from models import User
from ..jinja import templates
import shutil

router = APIRouter()

@router.get("/{post_id}", name="post", response_class=HTMLResponse)
async def post_detail(request: Request, post_id: int, 
                      current_user: User = Depends(optional_current_user), db: Session = Depends(get_db)):
    if (not current_user):
        return RedirectResponse(url=request.url_for(
            "home",
        ), status_code=status.HTTP_303_SEE_OTHER)
    post = PostService.get_post_by_id(db, post_id)
    post = PostService.attach_flags(db, [post], current_user.id if current_user else None)[0]
    post.comments = CommentService.attach_flags(db, post.comments, current_user.id if current_user else None)
    return templates.TemplateResponse(
        "post.html", 
        {
            "request": request, 
            "current_user": current_user, 
            "post": post
        })

@router.post("/{post_id}/delete", name="post_delete")
def post_delete(request: Request, post_id: int,
                current_user: User = Depends(optional_current_user),
                db: Session = Depends(get_db)):
    if not current_user:
        return RedirectResponse(url=request.url_for("login"), status_code=303)
    PostService.delete_post(db, post_id=post_id, user_id=current_user.id)
    return RedirectResponse(url=request.url_for("home"), status_code=303)

@router.post("/post_create", name="post_create", response_class=HTMLResponse)
async def post_create(
    request: Request,
    content: str = Form(...),
    image: Optional[UploadFile] = File(None),
    current_user: User = Depends(optional_current_user),
    db: Session = Depends(get_db)
):
    if not current_user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    image_path = None
    if image and image.filename:
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        filename = f"{timestamp}_{image.filename}"
        file_path = f"static/uploads/{filename}"
        
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)
        
        image_path = f"/static/uploads/{filename}"
    
    post_data = PostCreate(content=content)
    PostService.post_create(db, post_data, current_user.id, image_path)
    
    return RedirectResponse(url=request.url_for(
            "home",
        ), status_code=303)

@router.post("/{post_id}/comments/create", name="comment_create", response_class=HTMLResponse)
async def comment_create(
    request: Request,
    post_id: int,
    content: str = Form(...),
    current_user: User = Depends(optional_current_user),
    db: Session = Depends(get_db)
):
    if not current_user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    comment_data = CommentCreate(content=content)
    CommentService.comment_create(db, comment_data, current_user.id, post_id)
    
    return RedirectResponse(url=request.url_for(
            "post", 
            post_id=post_id
        ), status_code=303)

@router.post("/{post_id}/comments/{comment_id}/delete", name="comment_delete")
def comment_delete(request: Request, post_id: int, comment_id: int, current_user: User = Depends(optional_current_user), db: Session = Depends(get_db)):
    if not current_user:
        return RedirectResponse(url=request.url_for("login"), status_code=303)
    CommentService.delete_comment(db, comment_id=comment_id, user_id=current_user.id)
    return RedirectResponse(url=request.headers.get("referer", "/"), status_code=303)

@router.post("/{post_id}/like", name="post_like")
def post_like(request: Request, post_id: int, current_user: User = Depends(optional_current_user), db: Session = Depends(get_db)):
    if not current_user:
        return RedirectResponse(url=request.url_for("login"), status_code=303)
    PostService.toggle_like(db, user_id=current_user.id, post_id=post_id)
    return RedirectResponse(url=request.headers.get("referer", "/"), status_code=303)

@router.post("/{post_id}/comments/{comment_id}/like", name="comment_like")
def comment_like(request: Request, post_id: int, comment_id: int, current_user: User = Depends(optional_current_user), db: Session = Depends(get_db)):
    if not current_user:
        return RedirectResponse(url=request.url_for("login"), status_code=303)
    CommentService.toggle_like(db, user_id=current_user.id, comment_id=comment_id)
    return RedirectResponse(url=request.headers.get("referer", "/"), status_code=303)