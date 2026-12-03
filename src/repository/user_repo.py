from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.model.user import User


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session


    async def create_user(self,user:User):
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user
    async def fetch_by_email(self,email:str):
        statement = select(User).where(User.email == email)
        result = await self.session.execute(statement)
        return result.scalar_one_or_none()
