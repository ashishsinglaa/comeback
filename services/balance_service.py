from sqlalchemy.orm import Session
from sqlalchemy import select
from models.balance import UserBalance
from schemas.user import UserBalance as UserBalanceSchema
from models.user import User
from sqlalchemy.exc import IntegrityError
from exceptions.balance_exceptions import BalanceUpdationFailed, NoBalanceFound


def create_zero_balance(user_id: int, session: Session):
    zero_balance = UserBalance(balance=0, user_id=user_id)
    session.add(zero_balance)


def get_user_balance_data(user: User, session: Session):
    query = select(UserBalance).where(UserBalance.user_id == user.id)
    balance_data = session.scalars(query).one_or_none()

    if balance_data is None:
        raise NoBalanceFound

    user_balance = UserBalanceSchema(
        user_id=balance_data.user_id, balance=balance_data.balance
    )

    return user_balance


def deposit_service(amount: float, user: User, session: Session):
    query = select(UserBalance).where(UserBalance.user_id == user.id)
    user_balance_data = session.scalar(query)

    if user_balance_data is None:
        raise NoBalanceFound

    user_balance_data.balance += amount

    try:
        session.commit()
    except IntegrityError:
        raise BalanceUpdationFailed

    return user_balance_data


def deduct_balance_service(amount: float, user: User, session: Session):
    query = select(UserBalance).where(UserBalance.user_id == user.id)
    user_balance_data = session.scalar(query)

    if user_balance_data is None:
        raise NoBalanceFound

    user_balance_data.balance -= amount

    return user_balance_data

def credited_balance_service(amount: float, session: Session, user: User):
    query = select(UserBalance).where(UserBalance.user_id == user.id)
    user_balance_data = session.scalar(query)
    
    if user_balance_data is None:
        raise NoBalanceFound
    
    user_balance_data.balance += amount
    session.add(user_balance_data)
    return user_balance_data