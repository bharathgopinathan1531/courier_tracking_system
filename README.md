# Courier Tracking System

## Author
**Bharath G**

---

## Project Overview

Courier Tracking System is a FastAPI-based backend application used to manage:

- Customers
- Packages
- Shipments
- Tracking Information

The system allows users to create and manage courier deliveries while tracking shipment status and package location.

---

## Tech Stack

- Python 3.x
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- Uvicorn

---

## Features

### Customer Management
- Add Customer
- View Customers
- Update Customer
- Delete Customer

### Package Management
- Add Package
- View Packages
- Update Package
- Delete Package

### Shipment Management
- Create Shipment
- View Shipments
- Update Shipment Status

### Tracking Management
- Create Tracking
- View Tracking Details
- Track Package by Tracking ID
- Update Current Location

---

## Business Rules

### Package Validation
- Package cannot be created for a non-existing customer.
- Package weight must be greater than 0.

### Shipment Validation
- Delivered shipments cannot be modified.

### Tracking Validation
- Tracking ID must be unique.

---

## API Documentation

After running the server, Swagger UI is available at:

http://127.0.0.1:8000/docs

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd courier_tracking_system
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
uvicorn main:app --reload
```

---

## Database

SQLite database:

```text
courier.db
```

Schema file:

```text
schema.sql
```

---

## SQL Tasks Implemented

1. Customers with highest number of shipments
2. Total delivered packages
3. List pending shipments
4. Monthly shipment report
5. Average delivery time
6. Rank customers by shipment count using Window Functions

---

## Project Structure

```text
courier_tracking_system/
│
├── routers/
│   ├── customer.py
│   ├── package.py
│   ├── shipment.py
│   └── tracking.py
│
├── Screenshots/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
├── schema.sql
├── requirements.txt
├── README.md
├── .gitignore
└── courier.db
```

---

## Submission

- GitHub Repository
- README.md
- SQL Schema Script
- Swagger API Screenshots

---
