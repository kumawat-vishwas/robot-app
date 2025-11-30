from fastapi import Header, HTTPException, status
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("API_KEY", "supersecret-api-key")

async def get_api_key(x_api_key: str = Header(..., alias="X-API-Key")) -> str:
    """
    Clients must send header: X-API-Key
    """
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"error": "Invalid or missing API key"},
        )
    return x_api_key
