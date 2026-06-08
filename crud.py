from sqlalchemy.orm import Session
from models import Customer
from models import Package
from models import Shipment
from models import Tracking


def create_customer(db: Session, customer):
    new_customer = Customer(
        name=customer.name,
        email=customer.email,
        phone=customer.phone,
        address=customer.address
    )

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return new_customer


def get_customers(db: Session):
    return db.query(Customer).filter(Customer.is_deleted == False).all()

def update_customer(db, customer_id, customer_data):
    customer = db.query(Customer).filter(Customer.id == customer_id).first()

    if customer:
        customer.name = customer_data.name
        customer.email = customer_data.email
        customer.phone = customer_data.phone
        customer.address = customer_data.address

        db.commit()
        db.refresh(customer)

    return customer


def delete_customer(db, customer_id):
    customer = db.query(Customer).filter(Customer.id == customer_id).first()

    if customer:
        customer.is_deleted = True
        db.commit()

    return {"message": "Customer soft deleted"}

    return {"error": "Customer not found"}

def create_package(db, package):
    
    customer = db.query(Customer).filter(
        Customer.id == package.customer_id
    ).first()

    if not customer:
        return {"error": "Customer not found"}

    if package.weight <= 0:
        return {"error": "Weight must be greater than 0"}

    new_package = Package(
        package_name=package.package_name,
        weight=package.weight,
        package_type=package.package_type,
        customer_id=package.customer_id
    )

    db.add(new_package)
    db.commit()
    db.refresh(new_package)

    return new_package


def get_packages(db, skip=0, limit=10):
    return db.query(Package).offset(skip).limit(limit).all()

def update_package(db, package_id, package_data):
    package = db.query(Package).filter(
        Package.id == package_id
    ).first()

    if not package:
        return {"error": "Package not found"}

    package.package_name = package_data.package_name
    package.weight = package_data.weight
    package.package_type = package_data.package_type
    package.customer_id = package_data.customer_id

    db.commit()
    db.refresh(package)

    return package


def delete_package(db, package_id):
    package = db.query(Package).filter(
        Package.id == package_id
    ).first()

    if not package:
        return {"error": "Package not found"}

    db.delete(package)
    db.commit()

    return {"message": "Package deleted"}

def create_shipment(db, shipment):
    
    package = db.query(Package).filter(
        Package.id == shipment.package_id
    ).first()

    if not package:
        return {"error": "Package not found"}

    new_shipment = Shipment(
        package_id=shipment.package_id,
        shipment_status=shipment.shipment_status
    )

    db.add(new_shipment)
    db.commit()
    db.refresh(new_shipment)

    return new_shipment


def get_shipments(db):
    return db.query(Shipment).all()

def update_shipment(db, shipment_id, shipment_data):
    
    shipment = db.query(Shipment).filter(
        Shipment.id == shipment_id
    ).first()

    if not shipment:
        return {"error": "Shipment not found"}

    # Business Rule
    if shipment.shipment_status == "Delivered":
        return {
            "error": "Delivered shipments cannot be modified"
        }

    shipment.shipment_status = shipment_data.shipment_status

    db.commit()
    db.refresh(shipment)

    return shipment

def create_tracking(db, tracking):
    
    shipment = db.query(Shipment).filter(
        Shipment.id == tracking.shipment_id
    ).first()

    if not shipment:
        return {"error": "Shipment not found"}

    existing = db.query(Tracking).filter(
        Tracking.tracking_id == tracking.tracking_id
    ).first()

    if existing:
        return {"error": "Tracking ID already exists"}

    new_tracking = Tracking(
        tracking_id=tracking.tracking_id,
        shipment_id=tracking.shipment_id,
        current_location=tracking.current_location
    )

    db.add(new_tracking)
    db.commit()
    db.refresh(new_tracking)

    return new_tracking


def get_tracking(db):
    return db.query(Tracking).all()

from datetime import datetime

def get_tracking_by_id(db, tracking_id):
    return db.query(Tracking).filter(
        Tracking.tracking_id == tracking_id
    ).first()


def update_tracking_location(db, tracking_id, location):

    tracking = db.query(Tracking).filter(
        Tracking.tracking_id == tracking_id
    ).first()

    if not tracking:
        return {"error": "Tracking not found"}

    tracking.current_location = location
    tracking.updated_time = datetime.utcnow()

    db.commit()
    db.refresh(tracking)

    return tracking

def get_shipment_history(db, shipment_id):
    return db.query(Tracking).filter(
        Tracking.shipment_id == shipment_id
    ).all()