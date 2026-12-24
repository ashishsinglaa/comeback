from pydantic import BaseModel, EmailStr, Field


# Register
class RegisterUserPayload(BaseModel):
    email: EmailStr
    password: str = Field(min_length=4)


class RegisterUserResponse(BaseModel):
    id: int
    email: str


# Login
class LoginUserPayload(RegisterUserPayload):
    pass


class LoginUserResponse(BaseModel):
    access_token: str


class UserProfile(BaseModel):
    id: int
    email: str


# balance
class UserBalance(BaseModel):
    user_id: int
    balance: float


class DepositPayload(BaseModel):
    amount: int | float = Field(gt=0)
