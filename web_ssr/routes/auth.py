from fastapi import APIRouter, Depends, status, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.orm import Session
from services.auth_service import AuthService
from schemas.schemas import UserCreate
from datetime import timedelta
from models import User
from deps import optional_current_user, get_db
from ..jinja import templates

router = APIRouter()

@router.get("/register", name="web_register", response_class=HTMLResponse)
async def register_page(request: Request, current_user: User = Depends(optional_current_user), db: Session = Depends(get_db)):
    if current_user:
        return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)
    return templates.TemplateResponse(
        "register.html",
        {"request": request, "title": "Реєстрація", "form": {}, "errors": {}, "current_user": None}
    )

@router.post("/register_form", name="register_form", response_class=HTMLResponse)
async def register_form(
    request: Request,
    first_name: str = Form(...),
    last_name: str = Form(...),
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    password_confirm: str = Form(...),
    db: Session = Depends(get_db),
):
    first_name = first_name.strip()
    last_name = last_name.strip()
    username = username.strip()
    email = email.strip().lower()

    errors = {}
    if not first_name:
        errors["first_name"] = "Вкажіть ім’я"
    if not last_name:
        errors["last_name"] = "Вкажіть прізвище"
    if password != password_confirm:
        errors["password_confirm"] = "Паролі не співпадають"
    if AuthService.get_user_by_username(db, username):
        errors["username"] = "Ім'я користувача вже зайняте"
    if AuthService.get_user_by_email(db, email):
        errors["email"] = "Електронна пошта вже зареєстрована"

    if errors:
        return templates.TemplateResponse(
            "register.html",
            {
                "request": request,
                "title": "Реєстрація",
                "form": {
                    "first_name": first_name,
                    "last_name": last_name,
                    "username": username,
                    "email": email,
                },
                "errors": errors,
                "current_user": None
            },
            status_code=status.HTTP_400_BAD_REQUEST,
        )

    user_data = UserCreate(
        username=username,
        email=email,
        password=password,
        first_name=first_name,
        last_name=last_name,
    )

    AuthService.create_user(db, user_data)
    return RedirectResponse(url="/auth/login", status_code=status.HTTP_303_SEE_OTHER)

@router.get("/login", name="web_login", response_class=HTMLResponse)
async def login(request: Request, current_user: User = Depends(optional_current_user), db: Session = Depends(get_db)):
    if current_user:
        return RedirectResponse(url=request.url_for(
            "home",
        ), status_code=status.HTTP_303_SEE_OTHER)
    return templates.TemplateResponse("login.html", {"request": request, "current_user": None, "form": {}, "error": None })

@router.post("/login_form", name="login_form", response_class=HTMLResponse)
async def login_form(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = AuthService.authenticate_user(db, username, password)
    if not user:
        return templates.TemplateResponse(
            "login.html",
            {
                "request": request,
                "form": {
                    "username": username
                },
                "error": "Невірний логін або пароль",
                "current_user": None
            },
            status_code=status.HTTP_400_BAD_REQUEST,
        )
    access_token_expires = timedelta(minutes=30)
    access_token = AuthService.create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    
    response = RedirectResponse(url=request.url_for(
            "home",
        ), status_code=status.HTTP_303_SEE_OTHER)
    response.set_cookie(key="access_token", value=access_token, httponly=True, secure=False, max_age=1800, path="/")
    return response

@router.get("/logout", name="logout", response_class=HTMLResponse)
async def logout(request: Request):
    response = RedirectResponse(url=request.url_for(
            "home",
        ), status_code=status.HTTP_303_SEE_OTHER)
    response.delete_cookie(key="access_token")
    return response