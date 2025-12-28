from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List, Optional
import shutil
import os
from uuid import uuid4

from database import get_db
from deps import current_user, optional_current_user
from services import PostService
from schemas.schemas import PostCreate, PostUpdate, PostResponse, PostResponseDetailed
from models import User, Post

router = APIRouter(prefix="/api/posts", tags=["Posts"])

@router.get("/", response_model=List[PostResponseDetailed])
def get_all_posts(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    viewer: Optional[User] = Depends(optional_current_user)
):
    posts = PostService.get_all_posts(db, skip=skip, limit=limit)
    posts = [p for p in posts if p.author is not None]
    viewer_id = viewer.id if viewer else None
    posts = PostService.attach_flags(db, posts, viewer_id)

    result = []
    for post in posts:
        result.append(PostResponseDetailed(
            id=post.id,
            content=post.content,
            image_path=post.image_path,
            created_at=post.created_at,
            author=post.author,
            likes_count=len(post.likes),
            comments_count=len(post.comments),
            is_liked=post.is_liked
        ))
    return result

@router.get("/{post_id}", response_model=PostResponseDetailed)
def get_post(
    post_id: int,
    db: Session = Depends(get_db),
    viewer: Optional[User] = Depends(optional_current_user)
):
    post = PostService.get_post_by_id(db, post_id)
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Пост не знайдено"
        )

    viewer_id = viewer.id if viewer else None
    posts = PostService.attach_flags(db, [post], viewer_id)
    post = posts[0]

    return PostResponseDetailed(
        id=post.id,
        content=post.content,
        image_path=post.image_path,
        created_at=post.created_at,
        author=post.author,
        likes_count=len(post.likes),
        comments_count=len(post.comments),
        is_liked=post.is_liked
    )

@router.post("/", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
def create_post(
    post_data: PostCreate,
    db: Session = Depends(get_db),
    current: User = Depends(current_user)
):
    new_post = PostService.post_create(db, post_data, current.id)
    return new_post

@router.post("/with-image", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
async def create_post_with_image(
    content: str = Form(...),
    image: UploadFile = File(...),
    db: Session = Depends(get_db),
    current: User = Depends(current_user)
):
    allowed_extensions = {".jpg", ".jpeg", ".png", ".gif", ".webp"}
    file_ext = os.path.splitext(image.filename)[1].lower()

    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Непідтримуваний формат файлу. Дозволені: jpg, jpeg, png, gif, webp"
        )

    filename = f"{uuid4()}{file_ext}"
    file_path = f"static/uploads/{filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    post_data = PostCreate(content=content)
    new_post = PostService.post_create(db, post_data, current.id, image_path=f"/static/uploads/{filename}")
    return new_post

@router.put("/{post_id}", response_model=PostResponse)
def update_post(
    post_id: int,
    post_data: PostUpdate,
    db: Session = Depends(get_db),
    current: User = Depends(current_user)
):
    post = PostService.get_post_by_id(db, post_id)
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Пост не знайдено"
        )

    if post.user_id != current.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Немає прав на редагування цього поста"
        )

    post.content = post_data.content
    db.commit()
    db.refresh(post)
    return post

@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(
    post_id: int,
    db: Session = Depends(get_db),
    current: User = Depends(current_user)
):
    try:
        PostService.delete_post(db, post_id, current.id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Пост не знайдено"
        )
    except PermissionError:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Немає прав на видалення цього поста"
        )

@router.post("/{post_id}/like", status_code=status.HTTP_200_OK)
def toggle_like(
    post_id: int,
    db: Session = Depends(get_db),
    current: User = Depends(current_user)
):
    post = PostService.get_post_by_id(db, post_id)
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Пост не знайдено"
        )

    is_liked = PostService.toggle_like(db, current.id, post_id)
    return {"is_liked": is_liked, "message": "Лайк додано" if is_liked else "Лайк видалено"}
