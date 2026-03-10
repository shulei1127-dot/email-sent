from app.models.inspector import Inspector
from app.repositories.base_repository import BaseRepository


class InspectorRepository(BaseRepository[Inspector]):
    def __init__(self) -> None:
        super().__init__(Inspector)
