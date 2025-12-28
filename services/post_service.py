from sqlalchemy.orm import Session
from sqlalchemy import select
from models.models import Post, User, Like
from schemas.schemas import PostCreate
from typing import List, Optional

class PostService:
    @staticmethod
    def post_create(db: Session, post: PostCreate, user_id: int, image_path: Optional[str] = None):
        db_post = Post(
            content=post.content,
            image_path=image_path,
            user_id=user_id
        )
        db.add(db_post)
        db.commit()
        db.refresh(db_post)
        return db_post
    
    @staticmethod
    def get_all_posts(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Post).order_by(Post.created_at.desc()).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_post_by_id(db: Session, post_id: int):
        return db.query(Post).filter(Post.id == post_id).first()
    
    @staticmethod
    def get_user_posts(db: Session, user_id: int):
        return db.query(Post).filter(Post.user_id == user_id).order_by(Post.created_at.desc()).all()
    
    @staticmethod
    def delete_post(db: Session, post_id: int, user_id: int) -> None:
        post = db.query(Post).filter(Post.id == post_id).first()
        if not post:
            raise ValueError("Пост не знайдено")
        if post.user_id != user_id:
            raise PermissionError("Немає прав на видалення")
        db.delete(post)
        db.commit()

    @staticmethod
    def toggle_like(db: Session, user_id: int, post_id: int) -> bool:
        row = db.query(Like).filter_by(user_id=user_id, post_id=post_id).first()
        if row:
            db.delete(row); db.commit()
            return False
        db.add(Like(user_id=user_id, post_id=post_id))
        db.commit()
        return True
    
    @staticmethod
    def attach_flags(db: Session, posts: list[Post], viewer_id: Optional[int]) -> list[Post]:
        for p in posts:
            p.is_liked = False

        if not viewer_id:
            return posts

        liked_ids = set(
            db.execute(select(Like.post_id).where(Like.user_id == viewer_id)).scalars().all()
        )
        for p in posts:
            p.is_liked = p.id in liked_ids
        return posts