from fastapi import APIRouter, Depends
from schemas.common import SuccessResponse
from schemas.user import UserBalance, DepositPayload
from models.user import User
from database.session import get_db
from services.user_service import get_current_user
from services.balance_service import get_user_balance_data, deposit_service
from sqlalchemy.orm import Session

balance_router = APIRouter(prefix="/balance")


@balance_router.get("/", response_model=SuccessResponse[UserBalance])
def user_balance(
    user: User = Depends(get_current_user), session: Session = Depends(get_db)
):
    user_balance = get_user_balance_data(user=user, session=session)
    return SuccessResponse(response=user_balance)


@balance_router.post("/deposit", response_model=SuccessResponse[UserBalance])
def update_user_balance(
    payload: DepositPayload,
    user: User = Depends(get_current_user),
    session: Session = Depends(get_db),
):
    user_balance = deposit_service(amount=payload.amount, user=user, session=session)
    return SuccessResponse(response=user_balance)
