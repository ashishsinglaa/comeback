from fastapi import APIRouter, Depends
from schemas.trade import (
    BuyTradePayload,
    BuyTradeResponse,
    SellTradePayload,
    SellTradeResponse,
)
from sqlalchemy.orm import Session
from database.session import get_db
from models.user import User
from services.user_service import get_current_user
from services.trade_service import buy_trade_service, sell_trade_service

trade_router = APIRouter(prefix="/trade")


@trade_router.post("/buy", response_model=BuyTradeResponse)
def buy_trade(
    payload: BuyTradePayload,
    session: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    new_holding_data = buy_trade_service(trade_data=payload, session=session, user=user)
    return new_holding_data


@trade_router.post("/sell", response_model=SellTradeResponse)
def sell_trade(
    payload: SellTradePayload,
    session: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    trade_response = sell_trade_service(trade_data=payload, session=session, user=user)
    return trade_response
