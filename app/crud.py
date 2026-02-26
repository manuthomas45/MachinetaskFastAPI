from sqlalchemy.orm import Session
from fastapi import HTTPException,status
from . import models, schemas
from .utils import hash_password

def create_user(db: Session, user: schemas.UserCreate):

    name = user.name.strip()
    email = user.email.lower().strip()

    if not name:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Name cannot be empty"
        )


    existing_user = db.query(models.User).filter(
        models.User.email == email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )


    hashed_password = hash_password(user.password)

    db_user = models.User(
        name=name,
        email=email,
        password=hashed_password
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user

def get_users(db: Session):
    return db.query(models.User).all()


def get_user_by_id(db: Session, user_id: int):
    if user_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID"
        )
    user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user

def update_user(db: Session, user_id: int, user_update: schemas.UserUpdate):

    user = get_user_by_id(db, user_id)

    update_data = user_update.dict(exclude_unset=True)

    if "password" in update_data:
        update_data["password"] = hash_password(update_data["password"])

    for key, value in update_data.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)

    return user


def delete_user(db: Session, user_id: int):

    user = get_user_by_id(db, user_id)

    db.delete(user)
    db.commit()

    return {"message": "User deleted successfully"}