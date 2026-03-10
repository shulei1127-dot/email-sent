from app.db.base_class import Base

# Import models for metadata registration.
from app.models.customer import Customer  # noqa: E402,F401
from app.models.device import Device  # noqa: E402,F401
from app.models.inspector import Inspector  # noqa: E402,F401
from app.models.report import Report  # noqa: E402,F401
from app.models.user import User  # noqa: E402,F401
