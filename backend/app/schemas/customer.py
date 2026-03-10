from datetime import datetime

from pydantic import BaseModel, EmailStr


class CustomerBase(BaseModel):
    name: str
    contact_name: str | None = None
    contact_email: EmailStr | None = None


class CustomerCreate(CustomerBase):
    pass


class CustomerRead(CustomerBase):
    id: int
    created_at: datetime

    model_config = {"from_attributes": True}
