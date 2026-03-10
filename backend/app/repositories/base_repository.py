from typing import Generic, TypeVar

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.base_class import Base

ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository(Generic[ModelType]):
    def __init__(self, model: type[ModelType]) -> None:
        self.model = model

    def get(self, db: Session, entity_id: int) -> ModelType | None:
        return db.get(self.model, entity_id)

    def list(self, db: Session, limit: int = 100, offset: int = 0) -> list[ModelType]:
        stmt = select(self.model).offset(offset).limit(limit)
        return list(db.scalars(stmt).all())

    def create(self, db: Session, **payload: object) -> ModelType:
        entity = self.model(**payload)
        db.add(entity)
        db.flush()
        return entity
