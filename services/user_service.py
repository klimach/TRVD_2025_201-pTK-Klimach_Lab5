from sqlalchemy.orm import Session
from sqlalchemy import select, exists, func
from models.models import User, follows

class UserService:
    @staticmethod
    def follow_user(db: Session, current_user_id: int, target_user_id: int) -> None:
        if current_user_id == target_user_id:
            raise ValueError("Неможливо підписатися на себе")

        query = select(exists().where(
            (follows.c.follower_id == current_user_id) & (follows.c.following_id == target_user_id)
        ))
        if db.execute(query).scalar():
            return
        db.execute(follows.insert().values(follower_id=current_user_id, following_id=target_user_id))
        db.commit()

    @staticmethod
    def unfollow_user(db: Session, current_user_id: int, target_user_id: int) -> None:
        db.execute(
            follows.delete().where(
                (follows.c.follower_id == current_user_id) & (follows.c.following_id == target_user_id)
            )
        )
        db.commit()

    @staticmethod
    def is_following(db: Session, current_user_id: int, target_user_id: int) -> bool:
        query = select(exists().where(
            (follows.c.follower_id == current_user_id) & (follows.c.following_id == target_user_id)
        ))
        return db.execute(query).scalar()

    @staticmethod
    def count_follows(db: Session, user_id: int) -> tuple[int, int]:
        followers_count = db.execute(
            select(func.count()).select_from(follows).where(follows.c.following_id == user_id)
        ).scalar_one()
        following_count = db.execute(
            select(func.count()).select_from(follows).where(follows.c.follower_id == user_id)
        ).scalar_one()
        return followers_count, following_count

    @staticmethod
    def count_followers(db: Session, user_id: int) -> int:
        return db.execute(
            select(func.count()).select_from(follows).where(follows.c.following_id == user_id)
        ).scalar_one()

    @staticmethod
    def count_following(db: Session, user_id: int) -> int:
        return db.execute(
            select(func.count()).select_from(follows).where(follows.c.follower_id == user_id)
        ).scalar_one()