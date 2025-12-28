from fastapi import APIRouter, Request, Depends, status
from fastapi.responses import RedirectResponse, HTMLResponse
from sqlalchemy.orm import Session
from services import PostService, AuthService, UserService
from deps import optional_current_user, get_db
from models import User
from ..jinja import templates

router = APIRouter()

@router.get("/me", name="profile", response_class=HTMLResponse)
async def profile(request: Request, current_user: User = Depends(optional_current_user), db: Session = Depends(get_db)):
    if (not current_user):
        return RedirectResponse(url=request.url_for(
            "home",
        ), status_code=status.HTTP_303_SEE_OTHER)
    posts = PostService.get_user_posts(db, current_user.id)
    posts = PostService.attach_flags(db, posts, current_user.id if current_user else None)
    return templates.TemplateResponse(
        "profile.html", 
        {
            "request": request, 
            "user": current_user, 
            "current_user": current_user, 
            "posts": posts
        })

@router.get("/{user_id}", name="profile", response_class=HTMLResponse)
async def profile_by_user_id(request: Request, user_id: int, current_user: User = Depends(optional_current_user),db: Session = Depends(get_db)):
    if (not current_user):
        return RedirectResponse(url=request.url_for(
            "home",
        ), status_code=status.HTTP_303_SEE_OTHER)
    target_user = AuthService.get_user_by_id(db, user_id)
    posts = PostService.get_user_posts(db, target_user.id)
    posts = PostService.attach_flags(db, posts, current_user.id if current_user else None)
    is_following = UserService.is_following(db, current_user_id=current_user.id, target_user_id=target_user.id)
    return templates.TemplateResponse(
        "profile.html", 
        {
            "request": request, 
            "user": target_user, 
            "current_user": current_user, 
            "is_following": is_following, 
            "posts": posts
        })

@router.post("/{user_id}/follow", name="do_follow", response_class=HTMLResponse)
async def do_follow(request: Request, user_id: int, current_user: User = Depends(optional_current_user), db: Session = Depends(get_db)):
    if not current_user:
        return RedirectResponse(url=request.url_for("login"), status_code=303)
    UserService.follow_user(db, current_user_id=current_user.id, target_user_id=user_id)
    return RedirectResponse(
        url=request.url_for(
            "profile",
            user_id=user_id
        ), status_code=303)

@router.post("/{user_id}/unfollow", name="do_unfollow", response_class=HTMLResponse)
async def do_unfollow(request: Request, user_id: int, current_user: User = Depends(optional_current_user), db: Session = Depends(get_db)):
    if not current_user:
        return RedirectResponse(url=request.url_for("login"), status_code=303)
    UserService.unfollow_user(db, current_user_id=current_user.id, target_user_id=user_id)
    return RedirectResponse(
        url=request.url_for(
            "profile",
            user_id=user_id
        ), status_code=303)