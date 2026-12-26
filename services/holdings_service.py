from models.user import User
from sqlalchemy.orm import Session
from sqlalchemy import select
from models.holding import Holding
from exceptions.holding_exceptions import NoHoldingFound
from models.instruments import Instrument


def get_user_holdings(user: User, session: Session):
    query = select(Holding).where(Holding.user_id == user.id)
    user_holdings = session.scalars(query).all()

    if user_holdings is None:
        raise NoHoldingFound

    instruments = session.scalars(select(Instrument)).all()

    instruments_by_id = {}

    for instrument in instruments:
        instruments_by_id[instrument.id] = instrument

    user_holding_details = []

    for user_holding in user_holdings:
        instrument_details = instruments_by_id[user_holding.instrument_id]
        user_holding_details.append(
            {
                "id": instrument_details.id,
                "symbol": instrument_details.symbol,
                "price": instrument_details.price,
                "quantity": user_holding.quantity,
            }
        )

    return user_holding_details
