#!/usr/bin/env python
"""Script to promote a user to admin role"""
import sys
from sqlalchemy.orm import Session
from database.database import SessionLocal, engine, Base
from models.models import User, RoleEnum

def make_admin(username: str):
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.username == username).first()
        if not user:
            print(f"Error: User '{username}' not found")
            return False

        if user.role == RoleEnum.admin:
            print(f"User '{username}' is already an admin")
            return True

        user.role = RoleEnum.admin
        db.commit()
        print(f"Successfully promoted '{username}' to admin")
        return True
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
        return False
    finally:
        db.close()

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python make_admin.py <username>")
        sys.exit(1)

    username = sys.argv[1]
    success = make_admin(username)
    sys.exit(0 if success else 1)
