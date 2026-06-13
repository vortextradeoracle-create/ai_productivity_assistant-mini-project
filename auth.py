import os
from dotenv import load_dotenv
from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

load_dotenv()

SECRET_TOKEN = os.getenv("API_SECRET_TOKEN")

if not SECRET_TOKEN:
    raise RuntimeError("API_SECRET_TOKEN is missing in environment variables")

security = HTTPBearer()

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)) -> None:

    token = credentials.credentials

    if token != SECRET_TOKEN:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )