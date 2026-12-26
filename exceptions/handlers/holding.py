from exceptions.holding_exceptions import NoHoldingFound
from fastapi import Request, status
from fastapi.responses import JSONResponse


async def no_holding_found_handler(req: Request, exc: NoHoldingFound):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND, content={"error": "No holding found"}
    )
