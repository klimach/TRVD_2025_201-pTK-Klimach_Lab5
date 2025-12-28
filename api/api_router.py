from fastapi import APIRouter
from api.routes import auth, posts, comments, users

api_router = APIRouter()

api_router.include_router(auth.router)
api_router.include_router(posts.router)
api_router.include_router(comments.router)
api_router.include_router(users.router)
