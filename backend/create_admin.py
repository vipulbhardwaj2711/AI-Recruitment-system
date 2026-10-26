
import getpass

import bcrypt
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Admin


def create_admin():
    db: Session = SessionLocal()

    try:
        full_name = input("Admin full name: ").strip()
        email = input("Admin email: ").strip().lower()
        password = getpass.getpass("Admin password: ")
        confirm_password = getpass.getpass("Confirm password: ")

        if not full_name or not email or not password:
            print("Error: All fields are required.")
            return

        if password != confirm_password:
            print("Error: Passwords do not match.")
            return

        if len(password) < 12:
            print("Error: Use a password with at least 12 characters.")
            return

        existing_admin = (
            db.query(Admin)
            .filter(Admin.email == email)
            .first()
        )

        if existing_admin:
            print("Error: An admin with this email already exists.")
            return

        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        admin = Admin(
            full_name=full_name,
            email=email,
            password_hash=password_hash,
            is_active=True,
        )

        db.add(admin)
        db.commit()

        print(f"Admin created successfully: {email}")

    except Exception as error:
        db.rollback()
        print(f"Error creating admin: {error}")

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()
