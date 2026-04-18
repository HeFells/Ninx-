from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db_session
from app.controllers.auth_controller import AuthController
from app.schemas.auth import TokenResponse
from app.schemas.user import UserCreate, UserLogin, UserOut

router = APIRouter()


@router.post('/register', response_model=UserOut)
def register(payload: UserCreate, db: Session = Depends(get_db_session)):
    return AuthController(db).register(payload)


@router.post('/login', response_model=TokenResponse)
def login(payload: UserLogin, db: Session = Depends(get_db_session)):
    return AuthController(db).login(payload)
