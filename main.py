from fastapi import FastAPI
from database.session import get_db
from sqlalchemy import text
from fastapi import Depends
from sqlalchemy.orm import Session
from exceptions.user_exceptions import (
    EmailAlreadyExists,
    InvalidEmailOrPassword,
    InvalidToken,
    TokenMissing,
)
from exceptions.handlers.user import (
    email_already_register_handler,
    invalid_email_or_password_handler,
    invalid_token_handler,
    token_missing_handler,
)
from exceptions.handlers.balance import (
    balance_updation_failed_handler,
    no_balance_found_handler,
    insufficient_balance_handler,
)
from fastapi.security import OAuth2PasswordBearer
from routes.auth import auth_router
from routes.balance import balance_router
from routes.instrument import instrument_router
from routes.trade import trade_router
from routes.holdings import holding_route
from exceptions.balance_exceptions import (
    BalanceUpdationFailed,
    NoBalanceFound,
    InsufficientBalance,
)
from exceptions.instrument_exceptions import (
    InstrumentNotFound,
    InstrumentAdditionFailed,
)
from exceptions.handlers.instrument import (
    instrument_not_found_handler,
    instrument_addition_failed,
)

from exceptions.holding_exceptions import NoHoldingFound
from exceptions.handlers.holding import no_holding_found_handler

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


app.add_exception_handler(EmailAlreadyExists, email_already_register_handler)
app.add_exception_handler(InvalidEmailOrPassword, invalid_email_or_password_handler)
app.add_exception_handler(InvalidToken, invalid_token_handler)
app.add_exception_handler(BalanceUpdationFailed, balance_updation_failed_handler)
app.add_exception_handler(TokenMissing, token_missing_handler)
app.add_exception_handler(NoBalanceFound, no_balance_found_handler)
app.add_exception_handler(InsufficientBalance, insufficient_balance_handler)
app.add_exception_handler(TokenMissing, token_missing_handler)
app.add_exception_handler(InstrumentNotFound, instrument_not_found_handler)
app.add_exception_handler(InstrumentAdditionFailed, instrument_addition_failed)
app.add_exception_handler(NoHoldingFound, no_holding_found_handler)

# routes
app.include_router(auth_router)
app.include_router(balance_router)
app.include_router(instrument_router)
app.include_router(trade_router)
app.include_router(holding_route)


@app.get("/health")
def check_health(session: Session = Depends(get_db)):
    session.execute(text("SELECT 1"))
    return {"status": "ok"}
