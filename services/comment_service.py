from sqlalchemy import select, exists
from sqlalchemy.orm import Session
from models.models import CommentLike, Comment
from schemas.schemas import CommentCreate
from typing import List, Optional

class CommentService:
    @staticmethod
    def like_comment(db: Session, user_id: int, comment_id: int):
        exists_q = select(exists().where(
            (CommentLike.user_id == user_id) & (CommentLike.comment_id == comment_id)
        ))
        if db.execute(exists_q).scalar():
            return
        db.add(CommentLike(user_id=user_id, comment_id=comment_id))
        db.commit()

    @staticmethod
    def unlike_comment(db: Session, user_id: int, comment_id: int):
        db.query(CommentLike).filter_by(user_id=user_id, comment_id=comment_id).delete()
        db.commit()

    @staticmethod
    def count_comment_likes(db: Session, comment_id: int) -> int:
        return db.query(CommentLike).filter_by(comment_id=comment_id).count()
    
    @staticmethod
    def comment_create(db: Session, comment: CommentCreate, user_id: int, post_id: int):
        db_comment = Comment(
            content=comment.content,
            user_id=user_id,
            post_id=post_id
        )
        db.add(db_comment)
        db.commit()
        db.refresh(db_comment)
        return db_comment
    
    @staticmethod
    def delete_comment(
        db: Session,
        comment_id: int,
        user_id: int,
        allow_post_owner: bool = True,
    ) -> None:
        comment = db.query(Comment).filter(Comment.id == comment_id).first()
        if not comment:
            raise ValueError("Коментар не знайдено")

        is_comment_author = (comment.user_id == user_id)
        is_post_owner = allow_post_owner and (comment.post.user_id == user_id)

        if not (is_comment_author or is_post_owner):
            raise PermissionError("Немає прав на видалення коментаря")

        db.delete(comment)
        db.commit()

    @staticmethod
    def toggle_like(db: Session, user_id: int, comment_id: int) -> bool:
        row = db.query(CommentLike).filter_by(user_id=user_id, comment_id=comment_id).first()
        if row:
            db.delete(row) 
            db.commit()
            return False
        db.add(CommentLike(user_id=user_id, comment_id=comment_id))
        db.commit()
        return True

    @staticmethod
    def attach_flags(db: Session, comments: list[Comment], viewer_id: Optional[int]) -> list[Comment]:
        for comment in comments:
            comment.is_liked = False

        if not viewer_id:
            return comments

        liked_ids = set(
            db.execute(select(CommentLike.comment_id).where(CommentLike.user_id == viewer_id)).scalars().all()
        )
        for comment in comments:
            comment.is_liked = comment.id in liked_ids
        return comments