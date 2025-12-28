#!/usr/bin/env python
"""Script to check for posts with missing authors"""
from database.database import SessionLocal
from models.models import Post

def check_posts():
    db = SessionLocal()
    try:
        posts = db.query(Post).all()
        print(f"Total posts: {len(posts)}")
        print("-" * 80)

        for post in posts:
            author_info = "No author" if not post.author else f"{post.author.username} (ID: {post.author.id})"
            print(f"Post ID: {post.id} | user_id: {post.user_id} | Author: {author_info}")

        orphaned = db.query(Post).filter(Post.user_id == None).count()
        print(f"\nOrphaned posts (no user_id): {orphaned}")
    finally:
        db.close()

if __name__ == "__main__":
    check_posts()
