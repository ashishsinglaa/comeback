from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from models.instruments import Instrument
from exceptions.instrument_exceptions import (
    InstrumentAdditionFailed,
    InstrumentNotFound,
)
from sqlalchemy import select


def create_instrument_service(instrument_data, session: Session):
    new_instrument = Instrument(
        name=instrument_data.name,
        symbol=instrument_data.symbol,
        price=instrument_data.price,
        is_active=instrument_data.is_active,
    )
    session.add(new_instrument)

    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise InstrumentAdditionFailed

    return new_instrument


def get_instrument_by_id_service(id: int, session: Session):
    query = select(Instrument).where(Instrument.id == id)
    instrument = session.scalars(query).one_or_none()

    if instrument is None:
        raise InstrumentNotFound

    return instrument
