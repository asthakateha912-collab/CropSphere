from fastapi import HTTPException

from src.model.user import User
from src.schema.user_schema import UserRequest, LoginRequest
from src.utils.jwt_utils import generate_token


class UserService:

    def __init__(self, user_repo):
        self.user_repo = user_repo

    async def create_user(self, request: UserRequest):

        user = User(
            name=request.name,
            email=request.email,
            password=request.password,
            contact=request.contact,
            address=request.address
        )

        return await self.user_repo.create_user(user)

    async def fetch_by_email(self, email: str):

        user = await self.user_repo.fetch_by_email(email)

        return user

    async def signin(self, request: LoginRequest):

        user = await self.user_repo.fetch_by_email(request.email)

        if not user:
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

        if user.password != request.password:
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

        payload = {
            "user_id": user.id,
            "email": user.email,
            "role": user.role
        }

        token = generate_token(payload)

        return {
            "access_token": token,
            "token_type": "bearer"
        }