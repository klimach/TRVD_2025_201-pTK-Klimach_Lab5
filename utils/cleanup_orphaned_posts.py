#!/usr/bin/env python
"""Script to delete posts with no author"""
from database.database import SessionLocal
from models.models import Post

def cleanup_orphaned_posts():
    db = SessionLocal()
    try:
        orphaned = db.query(Post).filter(Post.user_id == None).all()

        if not orphaned:
            print("No orphaned posts found.")
            return

        print(f"Found {len(orphaned)} orphaned post(s):")
        for post in orphaned:
            print(f"  - Post ID: {post.id}, Content: {post.content[:50]}...")

        confirm = input("\nDelete these posts? (yes/no): ")
        if confirm.lower() == 'yes':
            for post in orphaned:
                db.delete(post)
            db.commit()
            print(f"✓ Deleted {len(orphaned)} orphaned post(s)")
        else:
            print("Cancelled.")
    finally:
        db.close()

if __name__ == "__main__":
    cleanup_orphaned_posts()
