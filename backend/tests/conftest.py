from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.db.session import get_db
from app.main import app
from app.models.customer import Customer
from app.models.device import Device
from app.models.inspector import Inspector


@pytest.fixture()
def db_session() -> Generator[Session, None, None]:
    engine = create_engine(
        "sqlite+pysqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
        future=True,
    )
    testing_session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine, class_=Session)

    Base.metadata.create_all(bind=engine)
    db = testing_session_local()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)
        engine.dispose()


@pytest.fixture()
def client(db_session: Session) -> Generator[TestClient, None, None]:
    def override_get_db() -> Generator[Session, None, None]:
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture()
def seeded_refs(db_session: Session) -> dict[str, int]:
    customer = Customer(
        name="Test Customer",
        contact_name="Smoke",
        contact_email="customer@example.com",
    )
    db_session.add(customer)
    db_session.flush()

    device = Device(
        customer_id=customer.id,
        device_code="TEST-DEV-001",
        name="Smoke Device",
        location="T1",
    )
    db_session.add(device)
    db_session.flush()

    inspector = Inspector(
        name="Smoke Inspector",
        email="inspector@example.com",
        phone="13000000000",
    )
    db_session.add(inspector)
    db_session.flush()
    db_session.commit()

    return {
        "customer_id": customer.id,
        "device_id": device.id,
        "inspector_id": inspector.id,
    }
