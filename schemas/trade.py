from pydantic import BaseModel


class BuyTradePayload(BaseModel):
    instrument_id: int
    quantity: int


class BuyTradeResponse(BuyTradePayload):
    pass


class SellTradePayload(BaseModel):
    instrument_id: int


class SellTradeResponse(BaseModel):
    symbol: str
    price: float
    quantity: int
    credited_balance: float
