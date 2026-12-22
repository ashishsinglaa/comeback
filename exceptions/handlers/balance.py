from fastapi import Request, status
from fastapi.responses import JSONResponse
from exceptions.balance_exceptions import BalanceUpdationFailed, NoBalanceFound


async def balance_updation_failed_handler(req: Request, exc: BalanceUpdationFailed):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"error": "Balance update failed"},
    )


async def no_balance_found_handler(req: Request, exc: NoBalanceFound):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"error": "No Balance Found"},
    )
