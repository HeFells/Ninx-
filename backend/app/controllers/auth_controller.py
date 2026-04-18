from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.schemas.auth import TokenResponse
from app.schemas.user import UserCreate, UserLogin, UserOut
from app.services.auth_service import AuthService


class AuthController:
    def __init__(self, db: Session):
        self.service = AuthService(UserRepository(db))

    def register(self, payload: UserCreate) -> UserOut:
        return UserOut.model_validate(self.service.register(payload))

    def login(self, payload: UserLogin) -> TokenResponse:
        token = self.service.login(payload)
        return TokenResponse(access_token=token)
