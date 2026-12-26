from schemas.trade import BuyTradePayload, SellTradePayload
from sqlalchemy.orm import Session
from models.user import User
from services.instrument_service import get_instrument_by_id_service
from services.balance_service import (
    get_user_balance_data,
    deduct_balance_service,
    credited_balance_service,
)
from exceptions.balance_exceptions import InsufficientBalance
from models.holding import Holding
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select
from exceptions.holding_exceptions import NoHoldingFound


def buy_trade_service(trade_data: BuyTradePayload, session: Session, user: User):

    instrument_id = trade_data.instrument_id

    # find instrument
    instrument = get_instrument_by_id_service(id=instrument_id, session=session)

    # check if user have enough balance
    required_balance = instrument.price * trade_data.quantity
    user_balance_data = get_user_balance_data(user=user, session=session)

    if user_balance_data.balance < required_balance:
        raise InsufficientBalance

    # Add instrument to user holdings and deduct balance
    holding_data = Holding(
        instrument_id=instrument_id, quantity=trade_data.quantity, user_id=user.id
    )
    session.add(holding_data)
    deduct_balance_service(amount=required_balance, user=user, session=session)

    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise error

    return holding_data


# TODO: need to add support for partial sell
def sell_trade_service(trade_data: SellTradePayload, session: Session, user: User):
    # verify instrument
    instrument_data = get_instrument_by_id_service(
        id=trade_data.instrument_id, session=session
    )

    # clear that holding
    query = select(Holding).where(
        Holding.user_id == user.id, Holding.instrument_id == trade_data.instrument_id
    )

    user_holding = session.scalar(query)

    if user_holding is None:
        raise NoHoldingFound

    session.delete(user_holding)

    # credited balance
    credited_amount = instrument_data.price * user_holding.quantity
    credited_balance_service(amount=credited_amount, session=session, user=user)

    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise error

    return {
        "symbol": instrument_data.symbol,
        "quantity": user_holding.quantity,
        "price": instrument_data.price,
        "credited_balance": credited_amount,
    }
