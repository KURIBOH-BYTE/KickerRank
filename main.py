from contextlib import asynccontextmanager
from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.staticfiles import StaticFiles

from business.db_entries import insert_db_entries
from business.errors import BusinessError
from persistence.database import SessionLocal, init_db
from service import game_endpoints, player_endpoints
from service.error_handler import business_error_handler, validation_error_handler


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    with SessionLocal() as session:
        insert_db_entries(session)
    yield


app = FastAPI(title="KickerRank", lifespan=lifespan)
app.add_exception_handler(BusinessError, business_error_handler)
app.add_exception_handler(RequestValidationError, validation_error_handler)
app.include_router(player_endpoints.router)
app.include_router(game_endpoints.router)
app.mount("/", StaticFiles(directory=Path(__file__).parent / "presentation", html=True), name="presentation")

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
