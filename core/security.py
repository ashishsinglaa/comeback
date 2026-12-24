from pwdlib import PasswordHash
from typing import TypedDict
from config import get_settings
from datetime import datetime, timezone, timedelta
from constants.core import ACCESS_TOKEN_EXPIRY_IN_HOURS
import jwt
from jwt.exceptions import InvalidTokenError
from fastapi import Depends
from fastapi.security import HTTPBearer
from exceptions.user_exceptions import InvalidToken, TokenMissing

settings = get_settings()

jwt_token_secret = settings.jwt_token_secret
jwt_token_algo = settings.jwt_token_algo

password_hash = PasswordHash.recommended()

bearer_scheme = HTTPBearer(auto_error=False)


def get_hashed_password(plain_password):
    return password_hash.hash(plain_password)


def validate_password(plain_password, db_password):
    return password_hash.verify(password=plain_password, hash=db_password)


# token
class TokenPayload(TypedDict):
    id: int
    email: str


def generate_token(id: int):
    current_time = datetime.now(timezone.utc)
    expiry_time = current_time + timedelta(hours=ACCESS_TOKEN_EXPIRY_IN_HOURS)
    expiry_timestamp = int(expiry_time.timestamp())
    issued_timestamp = int(current_time.timestamp())
    jwt_payload = {"sub": str(id), "iat": issued_timestamp, "exp": expiry_timestamp}
    return jwt.encode(
        algorithm=jwt_token_algo, key=jwt_token_secret, payload=jwt_payload
    )


def decode_token(credentials=Depends(bearer_scheme)):

    if credentials is None:
        raise TokenMissing

    if credentials.credentials is None:
        raise InvalidToken
    try:
        token_details = jwt.decode(
            credentials.credentials, jwt_token_secret, algorithms=[jwt_token_algo]
        )
        return int(token_details["sub"])
    except InvalidTokenError:
        raise InvalidToken
