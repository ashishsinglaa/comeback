from fastapi.responses import JSONResponse
from fastapi import status
from fastapi import Request
from exceptions.user_exceptions import (
    EmailAlreadyExists,
    InvalidEmailOrPassword,
    InvalidToken,
    TokenMissing,
)


async def email_already_register_handle(req: Request, exc: EmailAlreadyExists):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"error": "Email already registered"},
    )


async def invalid_email_or_password(req: Request, exc: InvalidEmailOrPassword):
    return JSONResponse(
        status_code=status.HTTP_401_UNAUTHORIZED,
        content={"error": "Email or password is incorrect"},
    )


async def invalid_token(req: Request, exc: InvalidToken):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"error": "Invalid User"},
        headers={"WWW-Authenticate": "Bearer"},
    )


async def token_missing_handler(req: Request, exc: TokenMissing):
    return JSONResponse(
        status_code=status.HTTP_401_UNAUTHORIZED, content={"error": "Token is missing"}
    )
