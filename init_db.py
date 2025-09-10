import os
import sys
from sqlalchemy.orm import Session

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.auth.auth import get_password_hash
from app.database.database import SessionLocal, engine
from app.models.models import Base, User


def init_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    # Check if admin user already exists
    admin_exists = db.query(User).filter(User.username == "admin").first()
    if not admin_exists:
        # Create admin user
        admin_user = User(
            email="admin@example.com",
            username="admin",
            hashed_password=get_password_hash("adminpassword"),
            is_active=True,
            is_admin=True
        )
        db.add(admin_user)
        db.commit()
        print("Admin user created successfully!")
    else:
        print("Admin user already exists.")
    
    db.close()


if __name__ == "__main__":
    print("Creating initial data...")
    init_db()
    print("Initial data created.")