# SoSo The Barber
## Database Design

---

## 1. Introduction

The SoSo The Barber application will use a relational database to store and manage information relating to customers, barbers, services, appointments, payments, sales, reviews, rewards, invoices, and administrative activity.

The database will be implemented using MariaDB as the primary relational database engine.

Django's ORM will be used to create and interact with the database.

The database design will follow normalization principles to reduce unnecessary duplication and maintain data integrity.

---

# 2. Database Design Principles

The database shall:

- Minimize duplicate information.
- Maintain clear relationships between records.
- Use primary keys to uniquely identify records.
- Use foreign keys to represent relationships.
- Use many-to-many relationships where appropriate.
- Maintain financial records accurately.
- Preserve important historical records.
- Support future expansion.
- Support the RESTful API.
- Support the future mobile application.

---

# 3. Core Entities

The primary entities in the system are:

```text
User
Profile
Barber
Service
ServiceCategory
Appointment
Haircut
Payment
PaymentTransaction
Sale
Tip
Review
Reward
LoyaltyAccount
LoyaltyTransaction
Invoice
InvoiceItem
Notification
SocialMediaLink
Promotion
AuditLog