from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from deps import current_user
from services import UserService, PostService, AuthService
from schemas.schemas import UserResponse, UserResponseDetailed, UserUpdate, PostResponseDetailed
from models import User

router = APIRouter(prefix="/api/users", tags=["Users"])

@router.get("/me", response_model=UserResponseDetailed)
def get_current_user_info(
    current: User = Depends(current_user),
    db: Session = Depends(get_db)
):
    followers_count, following_count = UserService.count_follows(db, current.id)
    return UserResponseDetailed(
        id=current.id,
        username=current.username,
        email=current.email,
        first_name=current.first_name,
        last_name=current.last_name,
        created_at=current.created_at,
        followers_count=followers_count,
        following_count=following_count
    )

@router.get("/{user_id}", response_model=UserResponseDetailed)
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Користувача не знайдено"
        )

    followers_count, following_count = UserService.count_follows(db, user.id)
    return UserResponseDetailed(
        id=user.id,
        username=user.username,
        email=user.email,
        first_name=user.first_name,
        last_name=user.last_name,
        created_at=user.created_at,
        followers_count=followers_count,
        following_count=following_count
    )

@router.get("/username/{username}", response_model=UserResponseDetailed)
def get_user_by_username(
    username: str,
    db: Session = Depends(get_db)
):
    user = AuthService.get_user_by_username(db, username)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Користувача не знайдено"
        )

    followers_count, following_count = UserService.count_follows(db, user.id)
    return UserResponseDetailed(
        id=user.id,
        username=user.username,
        email=user.email,
        first_name=user.first_name,
        last_name=user.last_name,
        created_at=user.created_at,
        followers_count=followers_count,
        following_count=following_count
    )

@router.put("/me", response_model=UserResponse)
def update_current_user(
    user_data: UserUpdate,
    current: User = Depends(current_user),
    db: Session = Depends(get_db)
):
    if user_data.email is not None:
        existing = AuthService.get_user_by_email(db, user_data.email)
        if existing and existing.id != current.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email вже використовується"
            )
        current.email = user_data.email

    if user_data.first_name is not None:
        current.first_name = user_data.first_name

    if user_data.last_name is not None:
        current.last_name = user_data.last_name

    if user_data.password is not None:
        current.hashed_password = AuthService.get_password_hash(user_data.password)

    db.commit()
    db.refresh(current)
    return current

@router.get("/{user_id}/posts", response_model=List[PostResponseDetailed])
def get_user_posts(
    user_id: int,
    db: Session = Depends(get_db),
    current: User = Depends(current_user)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Користувача не знайдено"
        )

    posts = PostService.get_user_posts(db, user_id)
    posts = PostService.attach_flags(db, posts, current.id)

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

@router.post("/{user_id}/follow", status_code=status.HTTP_200_OK)
def follow_user(
    user_id: int,
    current: User = Depends(current_user),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Користувача не знайдено"
        )

    try:
        UserService.follow_user(db, current.id, user_id)
        return {"message": "Успішно підписано"}
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.delete("/{user_id}/follow", status_code=status.HTTP_200_OK)
def unfollow_user(
    user_id: int,
    current: User = Depends(current_user),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Користувача не знайдено"
        )

    UserService.unfollow_user(db, current.id, user_id)
    return {"message": "Успішно відписано"}

@router.get("/{user_id}/is-following", status_code=status.HTTP_200_OK)
def check_following(
    user_id: int,
    current: User = Depends(current_user),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Користувача не знайдено"
        )

    is_following = UserService.is_following(db, current.id, user_id)
    return {"is_following": is_following}
