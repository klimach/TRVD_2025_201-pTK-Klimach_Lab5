from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from deps import optional_current_user, get_db
from models import User
from ..jinja import templates


router = APIRouter()

@router.get("/about", name="about", response_class=HTMLResponse)
async def about(
    request: Request,
    current_user: User = Depends(optional_current_user)
    ):
    return templates.TemplateResponse(
        "about.html", 
        {
            "request": request, 
            "current_user": current_user 
        })