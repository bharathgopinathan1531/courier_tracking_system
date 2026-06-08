from pydantic import BaseModel, EmailStr

class CustomerCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    address: str

class CustomerResponse(CustomerCreate):
    id: int

    class Config:
        from_attributes = True
        
class PackageCreate(BaseModel):
    package_name: str
    weight: float
    package_type: str
    customer_id: int


class PackageResponse(PackageCreate):
    id: int

    class Config:
        from_attributes = True 
        
class ShipmentCreate(BaseModel):
    package_id: int
    shipment_status: str


class ShipmentResponse(ShipmentCreate):
    id: int

    class Config:
        from_attributes = True 
        
class TrackingCreate(BaseModel):
    tracking_id: str
    shipment_id: int
    current_location: str


class TrackingResponse(TrackingCreate):
    id: int

class Config:
    from_attributes = True
    
class Login(BaseModel):
    username: str
    password: str           
        
                      