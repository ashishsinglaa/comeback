from fastapi import Request, status
from fastapi.responses import JSONResponse
from exceptions.instrument_exceptions import (
    InstrumentAdditionFailed,
    InstrumentNotFound,
)


async def instrument_addition_failed(req: Request, exc: InstrumentAdditionFailed):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"error": "Unable to add instrument"},
    )


async def instrument_not_found_handler(req: Request, exc: InstrumentNotFound):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND, content={"error": "Instrument not found"}
    )
