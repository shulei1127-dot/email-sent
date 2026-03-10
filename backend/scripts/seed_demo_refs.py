import sys
from pathlib import Path

from sqlalchemy import select

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.db.session import SessionLocal
from app.models.customer import Customer
from app.models.device import Device
from app.models.inspector import Inspector


def main() -> None:
    db = SessionLocal()
    try:
        customer = db.scalar(select(Customer).where(Customer.name == 'Demo Customer'))
        if not customer:
            customer = Customer(name='Demo Customer', contact_name='Demo', contact_email='demo-customer@example.com')
            db.add(customer)
            db.flush()

        device = db.scalar(select(Device).where(Device.device_code == 'DEMO-DEV-001'))
        if not device:
            device = Device(
                customer_id=customer.id,
                device_code='DEMO-DEV-001',
                name='Demo Device',
                location='Demo Site',
            )
            db.add(device)
            db.flush()

        inspector = db.scalar(select(Inspector).where(Inspector.email == 'demo-inspector@example.com'))
        if not inspector:
            inspector = Inspector(name='Demo Inspector', email='demo-inspector@example.com', phone='13300000000')
            db.add(inspector)
            db.flush()

        db.commit()

        print(f'customer_id={customer.id}')
        print(f'device_id={device.id}')
        print(f'inspector_id={inspector.id}')
    finally:
        db.close()


if __name__ == '__main__':
    main()
