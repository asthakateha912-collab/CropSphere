from jose import jwt, JWTError
from dotenv import load_dotenv
from starlette.exceptions import HTTPException
import os

load_dotenv()


def generate_token(payload: dict):
    token = jwt.encode(
        claims=payload,
        key=os.getenv("TOKEN_KEY", "meranamehaikumkumkateha"),
        algorithm=os.getenv("TOKEN_ALGO", "HS256")
    )

    return token


def verify_token(token: str):
    try:
        payload = jwt.decode(
            token,
            key=os.getenv("TOKEN_KEY", "meranamehaikumkumkateha"),
            algorithms=[os.getenv("TOKEN_ALGO", "HS256")]
        )

        return payload

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized Access"
        )