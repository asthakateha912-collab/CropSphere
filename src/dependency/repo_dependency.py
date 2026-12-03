from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.db_config import get_session
from src.repository.user_repo import UserRepository
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from starlette.exceptions import HTTPException

from src.utils.jwt_utils import verify_token

security = HTTPBearer()


def authenticate(
    header: HTTPAuthorizationCredentials = Depends(security)
):
    token = header.credentials

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    payload = verify_token(token)

    return payload

def get_user_repository(session: AsyncSession = Depends(get_session)):
    return UserRepository(session)