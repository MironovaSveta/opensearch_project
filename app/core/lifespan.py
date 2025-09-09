import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from services.opensearch_client import client, create_index_if_not_exists


@asynccontextmanager
async def lifespan(app: FastAPI):
    await asyncio.to_thread(create_index_if_not_exists)

    yield  # App works after this point

    try:
        client.close()
        print("Shutdown complete: OpenSearch client closed")
    except Exception as e:
        print(f"Error during shutdown: {e}")
