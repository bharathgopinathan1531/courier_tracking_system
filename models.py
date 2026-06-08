from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from database import Base
from sqlalchemy.orm import relationship

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True)
    phone = Column(String)
    address = Column(String)
    
    is_deleted = Column(Boolean,default=False)
    
class Package(Base):
    __tablename__= "packages"

    id = Column(Integer, primary_key=True, index=True)
    package_name = Column(String)
    weight = Column(Float)
    package_type = Column(String)

    customer_id = Column(
        Integer,
        ForeignKey("customers.id")
    )

    customer = relationship("Customer")
    
class Shipment(Base):
    __tablename__ = "shipments"

    id = Column(Integer, primary_key=True, index=True)

    package_id = Column(
        Integer,
        ForeignKey("packages.id")
    )

    shipment_status = Column(String)

    package = relationship("Package")
    
from sqlalchemy import DateTime
from datetime import datetime

class Tracking(Base):
    __tablename__ = "tracking"

    id = Column(Integer, primary_key=True, index=True)

    tracking_id = Column(
        String,
        unique=True
    )

    shipment_id = Column(
        Integer,
        ForeignKey("shipments.id")
    )

    current_location = Column(String)

    updated_time = Column(
        DateTime,
        default=datetime.utcnow
    )

    shipment = relationship("Shipment")       