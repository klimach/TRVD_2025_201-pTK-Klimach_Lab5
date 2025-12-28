#!/usr/bin/env python
"""Script to reset a user's password"""
import sys
from database.database import SessionLocal
from models.models import User
from services.auth_service import AuthService

def reset_password(username: str, new_password: str):
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.username == username).first()
        if not user:
            print(f"Error: User '{username}' not found")
            return False

        user.hashed_password = AuthService.get_password_hash(new_password)
        db.commit()
        print(f"Successfully reset password for user '{username}'")
        return True
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
        return False
    finally:
        db.close()

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python reset_password.py <username> <new_password>")
        print("Example: python reset_password.py oklimach newpass123")
        sys.exit(1)

    username = sys.argv[1]
    new_password = sys.argv[2]

    if len(new_password) < 6:
        print("Error: Password must be at least 6 characters long")
        sys.exit(1)

    success = reset_password(username, new_password)
    sys.exit(0 if success else 1)
