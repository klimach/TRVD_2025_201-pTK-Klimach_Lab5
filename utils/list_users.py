#!/usr/bin/env python
"""Script to list all users in the database"""
from database.database import SessionLocal
from models.models import User

def list_users():
    db = SessionLocal()
    try:
        users = db.query(User).all()
        if not users:
            print("No users found in the database")
            return

        print(f"{'ID':<5} {'Username':<20} {'Email':<30} {'Role':<10} {'Active':<10}")
        print("-" * 80)
        for user in users:
            print(f"{user.id:<5} {user.username:<20} {user.email:<30} {user.role.value:<10} {'Yes' if user.is_active else 'No':<10}")
    finally:
        db.close()

if __name__ == "__main__":
    list_users()
