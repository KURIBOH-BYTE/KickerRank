from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from business.errors import BusinessError, NotFoundError


async def business_error_handler(request: Request, error: BusinessError):
    status_code = 404 if isinstance(error, NotFoundError) else 400
    return JSONResponse(status_code=status_code, content={"error": str(error)})


async def validation_error_handler(request: Request, error: RequestValidationError):
    field = error.errors()[0]["loc"][-1]
    return JSONResponse(status_code=422, content={"error": f"Invalid or missing value: {field}."})
