from fastapi import FastAPI
from database.session import get_db
from sqlalchemy import text
from fastapi import Depends
from sqlalchemy.orm import Session
from models.base import Base
from services.user_service import create_user_service, login_user_service
from schemas.user import (
    RegisterUserPayload,
    RegisterUserResponse,
    LoginUserPayload,
    LoginUserResponse,
    UserProfile,
)
from exceptions.user_exceptions import (
    EmailAlreadyExists,
    InvalidEmailOrPassword,
    InvalidToken,
    TokenMissing,
)
from exceptions.handlers.user import (
    email_already_register_handler,
    invalid_email_or_password_handler,
    invalid_token_handler,
    token_missing_handler,
)
from fastapi import status
from fastapi.security import OAuth2PasswordBearer
from core.security import decode_token
from services.user_service import get_current_user

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


app.add_exception_handler(EmailAlreadyExists, email_already_register_handler)
app.add_exception_handler(InvalidEmailOrPassword, invalid_email_or_password_handler)
app.add_exception_handler(InvalidToken, invalid_token_handler)
app.add_exception_handler(TokenMissing, token_missing_handler)


@app.get("/health")
def check_health(session: Session = Depends(get_db)):
    session.execute(text("SELECT 1"))
    return {"status": "ok"}


@app.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
    response_model=RegisterUserResponse,
)
def user_register(payload: RegisterUserPayload, session: Session = Depends(get_db)):
    result = create_user_service(
        email=payload.email, plain_password=payload.password, session=session
    )
    return RegisterUserResponse(id=result.id, email=result.email)


@app.post("/login", status_code=status.HTTP_200_OK, response_model=LoginUserResponse)
def user_login(payload: LoginUserPayload, session: Session = Depends(get_db)):
    token = login_user_service(
        email=payload.email, plain_password=payload.password, session=session
    )

    return LoginUserResponse(access_token=token)


@app.get("/profile", response_model=UserProfile)
def user_profile(user=Depends(get_current_user)):
    return user
