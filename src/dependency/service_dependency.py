
from fastapi import Depends

from src.dependency.repo_dependency import get_user_repository
from src.repository.user_repo import UserRepository
from src.service.user_service import UserService
from src.service.irrigation_service import IrrigationService


def get_user_service(
    user_repo: UserRepository = Depends(get_user_repository)
):
    return UserService(user_repo)


def get_irrigation_service():
    return IrrigationService()

