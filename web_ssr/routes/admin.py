from fastapi import APIRouter, Depends, status, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.orm import Session
from services.admin_service import AdminUserService
from models import User
from deps import admin_user, optional_current_user, get_db
from ..jinja import templates

router = APIRouter()

@router.get("/", name="admin_panel", response_class=HTMLResponse)
async def admin_panel(
    request: Request,
    current_user: User = Depends(admin_user),
    db: Session = Depends(get_db),
    q: str = None,
    page: int = 1
):
    users = AdminUserService.list_users(db, q=q, page=page, size=20)
    return templates.TemplateResponse(
        "admin.html",
        {
            "request": request,
            "current_user": current_user,
            "users": users,
            "q": q or "",
            "page": page
        }
    )

@router.post("/users/{user_id}/deactivate", name="admin_deactivate_user")
async def deactivate_user(
    user_id: int,
    current_user: User = Depends(admin_user),
    db: Session = Depends(get_db)
):
    if user_id == current_user.id:
        return RedirectResponse(url="/admin?error=cannot_deactivate_self", status_code=status.HTTP_303_SEE_OTHER)

    AdminUserService.deactivate_user(db, user_id)
    return RedirectResponse(url="/admin", status_code=status.HTTP_303_SEE_OTHER)

@router.post("/users/{user_id}/delete", name="admin_delete_user")
async def delete_user(
    user_id: int,
    current_user: User = Depends(admin_user),
    db: Session = Depends(get_db)
):
    if user_id == current_user.id:
        return RedirectResponse(url="/admin?error=cannot_delete_self", status_code=status.HTTP_303_SEE_OTHER)

    AdminUserService.hard_delete_user(db, user_id)
    return RedirectResponse(url="/admin", status_code=status.HTTP_303_SEE_OTHER)
