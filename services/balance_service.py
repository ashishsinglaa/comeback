from sqlalchemy.orm import Session
from sqlalchemy import select, update
from models.balance import UserBalance
from schemas.user import UserBalance as UserBalanceSchema
from models.user import User
from sqlalchemy.exc import IntegrityError
from exceptions.balance_exceptions import BalanceUpdationFailed, NoBalanceFound


def create_zero_balance(user_id: int, session: Session):
    zero_balance = UserBalance(balance=0, user_id=user_id)
    session.add(zero_balance)


def get_user_balance(user: User, session: Session):
    query = select(UserBalance).where(UserBalance.user_id == user.id)
    balance_data = session.scalars(query).one_or_none()
    
    if balance_data is None:
        raise NoBalanceFound

    user_balance = UserBalanceSchema(
        user_id=balance_data.user_id, balance=balance_data.balance
    )

    return user_balance.__dict__


def update_balance(new_balance: float, user: User, session: Session):
    query = (
        update(UserBalance)
        .where(UserBalance.user_id == user.id)
        .values(balance=UserBalance.balance + new_balance)
    )
    session.execute(query)

    try:
        session.commit()
    except IntegrityError:
        raise BalanceUpdationFailed

    user_balance_query = select(UserBalance).where(UserBalance.user_id == user.id)
    user_balance = session.scalars(user_balance_query).one_or_none()
    
    if user_balance is None:
        raise NoBalanceFound

    return UserBalanceSchema(user_id=user_balance.user_id, balance=user_balance.balance)
