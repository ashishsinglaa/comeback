from fastapi import APIRouter, Depends, status
from schemas.instrument import CreateInstrumentPayload, CreateInstrumentResponse
from services.instrument_service import create_instrument_service
from sqlalchemy.orm import Session
from database.session import get_db

instrument_router = APIRouter(prefix="/instrument")


@instrument_router.post(
    "/create",
    response_model=CreateInstrumentResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_new_instrument(
    payload: CreateInstrumentPayload,
    session: Session = Depends(get_db),
):
    return create_instrument_service(instrument_data=payload, session=session)
