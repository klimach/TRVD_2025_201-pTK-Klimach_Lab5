from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from .routes.home import router as home
from .routes.about import router as about
from .routes.auth import router as auth
from .routes.profile import router as profile
from .routes.posts import router as posts
from .routes.admin import router as admin

router = APIRouter(default_response_class=HTMLResponse)

router.include_router(home, tags=["web:home"])
router.include_router(about, tags=["web:about"])
router.include_router(auth, prefix="/auth", tags=["web:auth"])
router.include_router(profile, prefix="/profile", tags=["web:profile"])
router.include_router(posts, prefix="/posts", tags=["web:posts"])
router.include_router(admin, prefix="/admin", tags=["web:admin"])