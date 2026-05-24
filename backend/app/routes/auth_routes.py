from fastapi import APIRouter, HTTPException

from sqlalchemy.orm import Session

from app.database.db import SessionLocal

from app.models.user_model import User

from app.auth.auth_handler import (
    hash_password,
    verify_password,
    create_access_token
)

router = APIRouter()


@router.post("/signup")
def signup(user: dict):

    db: Session = SessionLocal()

    existing_user = db.query(User).filter(
        User.email == user["email"]
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = User(

        username=user["username"],

        email=user["email"],

        password=hash_password(user["password"])
    )

    db.add(new_user)

    db.commit()

    db.close()

    return {
        "message": "User registered successfully"
    }


@router.post("/login")
def login(user: dict):

    db: Session = SessionLocal()

    existing_user = db.query(User).filter(
        User.email == user["email"]
    ).first()

    if not existing_user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    valid_password = verify_password(
        user["password"],
        existing_user.password
    )

    if not valid_password:

        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    token = create_access_token({

        "sub": existing_user.email
    })

    return {

        "access_token": token,

        "token_type": "bearer"
    }