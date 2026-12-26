from pydantic import BaseModel


class HoldingEntryResponse(BaseModel):
    id: int
    symbol: str
    price: float
    quantity: int
