from pydantic import BaseModel
from typing import Optional


class CreateInstrumentPayload(BaseModel):
    symbol: str
    name: str = ""
    price: float = 0.00
    is_active: Optional[bool] = True


class CreateInstrumentResponse(BaseModel):
    id: int
    symbol: str
    name: str
    price: float
    is_active: bool
