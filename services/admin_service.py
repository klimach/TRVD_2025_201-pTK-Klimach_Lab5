from sqlalchemy import select, or_, desc
from sqlalchemy.orm import Session
from models.models import User

class AdminUserService:
    @staticmethod
    def list_users(db: Session, q: str | None, page: int = 1, size: int = 20, order: str = "-created_at"):
        query = select(User)
        if q:
            like = f"%{q}%"
            query = query.where(or_(User.username.ilike(like),
                                  User.email.ilike(like),
                                  User.first_name.ilike(like),
                                  User.last_name.ilike(like)))
        if order.startswith("-"):
            query = query.order_by(desc(getattr(User, order[1:], User.created_at)))
        else:
            query = query.order_by(getattr(User, order, User.created_at))
        query = query.offset((page-1)*size).limit(size)
        return db.execute(query).scalars().all()

    @staticmethod
    def deactivate_user(db: Session, user_id: int) -> None:
        u = db.get(User, user_id)
        if not u:
            return
        u.is_active = False
        db.commit()

    @staticmethod
    def hard_delete_user(db: Session, user_id: int) -> None:
        u = db.get(User, user_id)
        if not u:
            return
        db.delete(u)
        db.commit()