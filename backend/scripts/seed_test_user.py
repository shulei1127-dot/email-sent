import os
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.core.security import hash_password
from app.db.session import SessionLocal
from app.models.user import User
from app.repositories.user_repository import UserRepository


def main() -> None:
    username = os.getenv("SEED_USERNAME", "admin")
    password = os.getenv("SEED_PASSWORD", "admin123456")

    repository = UserRepository()
    db = SessionLocal()
    try:
        user = repository.get_by_username(db, username)
        if user:
            user.password_hash = hash_password(password)
            user.is_active = True
            action = "updated"
        else:
            user = User(username=username, password_hash=hash_password(password), is_active=True)
            db.add(user)
            action = "created"

        db.commit()
        db.refresh(user)
        print(f"seed user {action}: username={user.username} id={user.id}")
        print(f"password={password}")
    finally:
        db.close()


if __name__ == "__main__":
    main()
