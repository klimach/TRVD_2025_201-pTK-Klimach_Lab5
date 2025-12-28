from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional

from database import get_db
from deps import current_user, optional_current_user
from services import CommentService, PostService
from schemas.schemas import CommentCreate, CommentUpdate, CommentResponse, CommentResponseDetailed
from models import User, Comment

router = APIRouter(prefix="/api/comments", tags=["Comments"])

@router.get("/post/{post_id}", response_model=List[CommentResponseDetailed])
def get_post_comments(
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

    comments = post.comments
    viewer_id = viewer.id if viewer else None
    comments = CommentService.attach_flags(db, comments, viewer_id)

    result = []
    for comment in comments:
        result.append(CommentResponseDetailed(
            id=comment.id,
            post_id=comment.post_id,
            content=comment.content,
            created_at=comment.created_at,
            author=comment.author,
            parent_id=comment.parent_id,
            likes_count=len(comment.likes),
            is_liked=comment.is_liked
        ))
    return result

@router.get("/{comment_id}", response_model=CommentResponseDetailed)
def get_comment(
    comment_id: int,
    db: Session = Depends(get_db),
    viewer: Optional[User] = Depends(optional_current_user)
):
    comment = db.query(Comment).filter(Comment.id == comment_id).first()
    if not comment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Коментар не знайдено"
        )

    viewer_id = viewer.id if viewer else None
    comments = CommentService.attach_flags(db, [comment], viewer_id)
    comment = comments[0]

    return CommentResponseDetailed(
        id=comment.id,
        post_id=comment.post_id,
        content=comment.content,
        created_at=comment.created_at,
        author=comment.author,
        parent_id=comment.parent_id,
        likes_count=len(comment.likes),
        is_liked=comment.is_liked
    )

@router.post("/post/{post_id}", response_model=CommentResponse, status_code=status.HTTP_201_CREATED)
def create_comment(
    post_id: int,
    comment_data: CommentCreate,
    db: Session = Depends(get_db),
    current: User = Depends(current_user)
):
    post = PostService.get_post_by_id(db, post_id)
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Пост не знайдено"
        )

    if comment_data.parent_id:
        parent_comment = db.query(Comment).filter(Comment.id == comment_data.parent_id).first()
        if not parent_comment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Батьківський коментар не знайдено"
            )
        if parent_comment.post_id != post_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Батьківський коментар не належить цьому посту"
            )

    new_comment = Comment(
        content=comment_data.content,
        user_id=current.id,
        post_id=post_id,
        parent_id=comment_data.parent_id
    )
    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)
    return new_comment

@router.put("/{comment_id}", response_model=CommentResponse)
def update_comment(
    comment_id: int,
    comment_data: CommentUpdate,
    db: Session = Depends(get_db),
    current: User = Depends(current_user)
):
    comment = db.query(Comment).filter(Comment.id == comment_id).first()
    if not comment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Коментар не знайдено"
        )

    if comment.user_id != current.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Немає прав на редагування цього коментаря"
        )

    comment.content = comment_data.content
    db.commit()
    db.refresh(comment)
    return comment

@router.delete("/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_comment(
    comment_id: int,
    db: Session = Depends(get_db),
    current: User = Depends(current_user)
):
    try:
        CommentService.delete_comment(db, comment_id, current.id, allow_post_owner=True)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Коментар не знайдено"
        )
    except PermissionError:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Немає прав на видалення цього коментаря"
        )

@router.post("/{comment_id}/like", status_code=status.HTTP_200_OK)
def toggle_like(
    comment_id: int,
    db: Session = Depends(get_db),
    current: User = Depends(current_user)
):
    comment = db.query(Comment).filter(Comment.id == comment_id).first()
    if not comment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Коментар не знайдено"
        )

    is_liked = CommentService.toggle_like(db, current.id, comment_id)
    return {"is_liked": is_liked, "message": "Лайк додано" if is_liked else "Лайк видалено"}
