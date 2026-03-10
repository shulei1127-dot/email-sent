from datetime import datetime

from pydantic import BaseModel, EmailStr


class InspectorBase(BaseModel):
    name: str
    email: EmailStr | None = None
    phone: str | None = None


class InspectorCreate(InspectorBase):
    pass


class InspectorRead(InspectorBase):
    id: int
    created_at: datetime

    model_config = {"from_attributes": True}
