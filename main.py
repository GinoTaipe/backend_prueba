from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from apis.firebase import router as firebase_router
from apis.persona import router as persona_router
from database_firebase import init_firebase


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    init_firebase()
    yield


app = FastAPI(title="Ejercicio1", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(persona_router)
app.include_router(firebase_router)


def main():
    import uvicorn

    uvicorn.run("main:app", reload=True)


if __name__ == "__main__":
    main()
