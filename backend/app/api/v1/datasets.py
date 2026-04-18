from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db_session
from app.controllers.catalog_controller import CatalogController

router = APIRouter()


@router.get('/')
def list_datasets(db: Session = Depends(get_db_session)):
    return CatalogController(db).list_datasets()
