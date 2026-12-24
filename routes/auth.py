from fastapi import APIRouter, status, Depends
from sqlalchemy.orm import Session
from schemas.user import (
    RegisterUserResponse,
    RegisterUserPayload,
    LoginUserPayload,
    LoginUserResponse,
    UserProfile,
)
from services.user_service import (
    create_user_service,
    login_user_service,
    get_current_user,
)
from database.session import get_db

auth_router = APIRouter(prefix="/auth")


@auth_router.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
    response_model=RegisterUserResponse,
)
def user_register(payload: RegisterUserPayload, session: Session = Depends(get_db)):
    result = create_user_service(
        email=payload.email, plain_password=payload.password, session=session
    )
    return RegisterUserResponse(id=result.id, email=result.email)


@auth_router.post(
    "/login", status_code=status.HTTP_200_OK, response_model=LoginUserResponse
)
def user_login(payload: LoginUserPayload, session: Session = Depends(get_db)):
    token = login_user_service(
        email=payload.email, plain_password=payload.password, session=session
    )

    return LoginUserResponse(access_token=token)


@auth_router.get("/profile", response_model=UserProfile)
def user_profile(user=Depends(get_current_user)):
    return user
