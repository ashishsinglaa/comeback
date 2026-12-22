from core.security import get_hashed_password, validate_password, generate_token
from models.user import User
from sqlalchemy.orm import Session
from sqlalchemy import select
from exceptions.user_exceptions import (
    EmailAlreadyExists,
    InvalidEmailOrPassword,
    InvalidToken,
)
from sqlalchemy.exc import IntegrityError
from core.user import get_normalized_email
from fastapi import Depends
from core.security import decode_token
from database.session import get_db
from schemas.user import UserProfile
from services.balance_service import create_zero_balance


def create_user_service(email: str, plain_password: str, session: Session):
    normalized_email = get_normalized_email(email)
    # validate if email is already available
    query = select(User).where(User.email == normalized_email)
    existing_user = session.scalar(query)
    if existing_user:
        raise EmailAlreadyExists()

    # Create a new user
    hashed_password = get_hashed_password(plain_password)
    new_user = User(email=normalized_email, password_hash=hashed_password)
    session.add(new_user)
    session.flush()
    create_zero_balance(new_user.id, session)
    try:
        session.commit()
        # FIX: integrity error of zero balance also throw email already register
    except IntegrityError as error:
        session.rollback()
        raise EmailAlreadyExists()
    return new_user


def login_user_service(email: str, plain_password: str, session: Session):

    # verify if this email exists in our db
    normalized_email = get_normalized_email(email)
    query = select(User).where(User.email == normalized_email)
    user = session.scalars(query).one_or_none()

    if user is None:
        raise InvalidEmailOrPassword

    # validate user password
    is_valid_password = validate_password(
        plain_password=plain_password, db_password=user.password_hash
    )
    if not is_valid_password:
        raise InvalidEmailOrPassword

    # generate token
    token = generate_token(id=user.id)
    return token


def get_current_user(
    user_id: int = Depends(decode_token), session: Session = Depends(get_db)
):
    query = select(User).where(User.id == user_id)
    user = session.scalars(query).one_or_none()

    if user is None:
        raise InvalidToken

    return UserProfile(**user.__dict__)
