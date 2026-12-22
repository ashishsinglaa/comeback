from fastapi import APIRouter, Depends
from schemas.common import SuccessResponse
from schemas.user import UserBalance, UpdateBalancePayload
from models.user import User
from database.session import get_db
from services.user_service import get_current_user
from services.balance_service import get_user_balance, update_balance
from sqlalchemy.orm import Session

user_router = APIRouter()


@user_router.get("/balance", response_model=SuccessResponse[UserBalance])
def user_balance(
    user: User = Depends(get_current_user), session: Session = Depends(get_db)
):
    user_balance = get_user_balance(user=user, session=session)
    return SuccessResponse(response=user_balance)


@user_router.post("/update_balance", response_model=SuccessResponse[UserBalance])
def update_user_balance(
    payload: UpdateBalancePayload,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_db),
):
    user_balance = update_balance(
        new_balance=payload.new_balance, user=user, session=session
    )
    return SuccessResponse(response=user_balance)
