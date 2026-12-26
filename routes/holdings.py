from fastapi.routing import APIRouter
from services.holdings_service import get_user_holdings
from models.user import User
from fastapi import Depends
from services.user_service import get_current_user
from sqlalchemy.orm import Session
from database.session import get_db
from schemas.holding import HoldingEntryResponse
from typing import List

holding_route = APIRouter(prefix="/holdings")


@holding_route.get("/", response_model=List[HoldingEntryResponse])
def get_holdings(
    user: User = Depends(get_current_user), session: Session = Depends(get_db)
):
    user_holdings = get_user_holdings(user=user, session=session)
    return user_holdings
