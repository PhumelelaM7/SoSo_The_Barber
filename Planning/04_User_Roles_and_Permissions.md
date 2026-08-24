# SoSo The Barber
## User Roles and Permissions

---

## 1. Introduction

SoSo The Barber will use role-based access control (RBAC) to ensure that users can only access functionality appropriate to their responsibilities.

The primary roles are:

- Customer
- Barber
- Owner
- Administrator

Each role will have its own dashboard and permissions.

The permission system shall be enforced on the server side using Django authentication, groups, permissions, and appropriate view-level access controls.

---

# 2. Role Overview

| Role | Purpose |
|---|---|
| Customer | Books services, receives haircuts, makes payments, leaves reviews, and manages rewards |
| Barber | Manages assigned appointments, records haircuts, verifies payments, and views personal performance |
| Owner | Manages the barber shop, barbers, services, sales, invoices, and business performance |
| Administrator | Has system-wide access for administration, monitoring, security, and financial oversight |

---

# 3. Customer

## 3.1 Customer Responsibilities

Customers are the primary users of the public-facing barber shop platform.

Customers shall be able to:

- Create an account
- Log in
- Manage their profile
- Browse hairstyles and services
- Select a barber
- Request appointments
- View appointment status
- Receive notifications
- Receive their haircut
- Access post-haircut checkout
- Make payments
- Leave tips
- View payment history
- Leave reviews
- Rate barbers
- Earn rewards
- Redeem rewards
- View their customer history

---

## 3.2 Customer Permissions

### Account

| Action | Permission |
|---|---|
| Register | Yes |
| Login | Yes |
| Logout | Yes |
| Edit own profile | Yes |
| View own profile | Yes |
| Delete own account | According to business policy |
| Change password | Yes |
| Reset forgotten password | Yes |

---

### Services

| Action | Permission |
|---|---|
| View services | Yes |
| Search services | Yes |
| Filter services | Yes |
| View service details | Yes |
| Add service to cart | Yes |
| Edit services | No |
| Delete services | No |
| Create services | No |

---

### Appointments

| Action | Permission |
|---|---|
| Create booking request | Yes |
| View own bookings | Yes |
| Cancel own booking | Yes, subject to cancellation policy |
| Modify pending booking | Yes, subject to rules |
| Approve booking | No |
| Reject booking | No |
| Complete haircut | No |
| View another customer's booking | No |

---

### Payments

| Action | Permission |
|---|---|
| View own payment amount | Yes |
| Pay after completed haircut | Yes |
| Select payment method | Yes |
| Make online payment | Yes |
| View own payment history | Yes |
| Record barber cash payment | No |
| Record EFT/POS payment | No |
| Verify payment | No |
| Approve payment | No |
| View another customer's payment | No |

---

### Tips

| Action | Permission |
|---|---|
| Leave tip | Yes |
| Select preset tip | Yes |
| Enter custom tip | Yes |
| View own tip history | Yes |
| View barber tips | No |
| Modify barber tip records | No |

---

### Reviews

| Action | Permission |
|---|---|
| Leave review | Yes |
| Rate service | Yes |
| Rate barber | Yes |
| Edit own review | According to review policy |
| Delete own review | According to review policy |
| View reviews | Yes |
| Moderate reviews | No |

---

### Rewards

| Action | Permission |
|---|---|
| View loyalty account | Yes |
| Earn points | Yes |
| View points | Yes |
| View reward history | Yes |
| Redeem rewards | Yes |
| Modify points manually | No |
| Create rewards | No |

---

### Customer History

Customers may view their own:

- Appointments
- Haircuts
- Payments
- Tips
- Reviews
- Rewards
- Invoices/receipts

Customers shall not access another customer's history.

---

# 4. Barber

## 4.1 Barber Responsibilities

Barbers are responsible for managing the operational side of their assigned services.

Barbers shall be able to:

- Log in
- View their schedule
- Receive booking requests
- Approve bookings
- Reject bookings
- View customer appointment information
- Record completed haircuts
- Record walk-in customers
- Record cash payments
- Record EFT/POS payments
- Verify payments
- View personal sales
- View personal tips
- View personal performance
- View personal invoices

---

## 4.2 Barber Permissions

### Account

| Action | Permission |
|---|---|
| Login | Yes |
| Logout | Yes |
| View own profile | Yes |
| Edit permitted profile information | Yes |
| Manage another barber's account | No |
| Change own role | No |

---

### Appointments

| Action | Permission |
|---|---|
| View own appointments | Yes |
| View assigned customer information | Yes |
| Receive booking requests | Yes |
| Approve booking | Yes |
| Reject booking | Yes |
| Mark appointment in progress | Yes |
| Mark haircut completed | Yes |
| Record no-show | Yes |
| Cancel appointment | According to business rules |
| Modify another barber's appointment | No |

---

### Haircut Records

| Action | Permission |
|---|---|
| Create haircut record | Yes |
| View own haircut records | Yes |
| Update own haircut record | According to policy |
| Delete haircut record | No |
| View another barber's haircut records | No |

---

### Payments

| Action | Permission |
|---|---|
| View payment for assigned customer | Yes |
| Record cash payment | Yes |
| Record EFT/POS payment | Yes |
| View online payment status | Yes |
| Verify payment | Yes |
| Reject payment | Yes, where appropriate |
| Modify another barber's payment | No |
| View all shop payments | No |

---

### Tips

| Action | Permission |
|---|---|
| View own tips | Yes |
| View tip associated with own service | Yes |
| Modify customer tip | No |
| View another barber's tips | No |

---

### Sales

| Action | Permission |
|---|---|
| View own sales | Yes |
| View own daily sales | Yes |
| View own weekly sales | Yes |
| View own monthly sales | Yes |
| Create sales record through approved workflow | Yes |
| Edit finalized sales | No |
| Delete finalized sales | No |
| View another barber's sales | No |

---

### Invoices

| Action | Permission |
|---|---|
| View own invoices | Yes |
| Download own invoices | Yes |
| Create official invoice | No |
| Edit official invoice | No |
| View another barber's invoice | No |

---

### Reviews

Barbers may:

- View reviews relating to their services.
- View their ratings.
- View their average rating.

Barbers shall not:

- Delete reviews.
- Modify customer reviews.
- Change ratings.

---

# 5. Owner

## 5.1 Owner Responsibilities

The owner is responsible for operating and managing the barber shop.

The owner shall have access to:

- Barber management
- Customer management
- Service management
- Appointment oversight
- Payment oversight
- Sales management
- Revenue reports
- Barber performance
- Invoice generation
- Loyalty management
- Review management
- Promotions

---

## 5.2 Owner Permissions

### Barber Management

| Action | Permission |
|---|---|
| View barbers | Yes |
| Add barber | Yes |
| Edit barber | Yes |
| Deactivate barber | Yes |
| View barber schedule | Yes |
| View barber performance | Yes |
| View barber sales | Yes |
| View barber tips | Yes |
| View barber invoices | Yes |

---

### Customer Management

| Action | Permission |
|---|---|
| View customers | Yes |
| View customer history | Yes |
| Edit customer information | According to policy |
| Deactivate customer account | Yes |
| View customer appointments | Yes |
| View customer payments | Yes |
| View customer reviews | Yes |
| View customer rewards | Yes |

---

### Service Management

| Action | Permission |
|---|---|
| Create service | Yes |
| View service | Yes |
| Edit service | Yes |
| Delete/deactivate service | Yes |
| Change price | Yes |
| Add service image | Yes |
| Manage categories | Yes |
| Set duration | Yes |

---

### Appointment Management

| Action | Permission |
|---|---|
| View all appointments | Yes |
| View barber appointments | Yes |
| Approve appointment | Yes |
| Reject appointment | Yes |
| Cancel appointment | Yes |
| Modify appointment | Yes |
| View appointment history | Yes |

---

### Payment Management

| Action | Permission |
|---|---|
| View all payments | Yes |
| View payment method | Yes |
| View payment status | Yes |
| View verification status | Yes |
| Verify payment | Yes |
| Reject payment | Yes |
| View payment history | Yes |
| View payment reports | Yes |

---

### Sales Management

| Action | Permission |
|---|---|
| View all sales | Yes |
| Approve sales | Yes |
| View barber sales | Yes |
| View daily revenue | Yes |
| View weekly revenue | Yes |
| View monthly revenue | Yes |
| View custom reports | Yes |

---

### Invoice Management

| Action | Permission |
|---|---|
| Generate barber invoice | Yes |
| View invoices | Yes |
| Edit invoice before finalization | Yes |
| Finalize invoice | Yes |
| Export invoice | Yes |
| Delete finalized invoice | No |

---

### Loyalty Management

| Action | Permission |
|---|---|
| View loyalty accounts | Yes |
| Configure reward rules | Yes |
| Create rewards | Yes |
| Modify reward levels | Yes |
| Manually adjust points | Yes |
| View loyalty reports | Yes |

---

### Review Management

| Action | Permission |
|---|---|
| View reviews | Yes |
| Moderate reviews | Yes |
| Hide inappropriate reviews | Yes |
| Delete inappropriate reviews | Yes |
| Modify customer rating | No |

---

# 6. Administrator

## 6.1 Administrator Responsibilities

The administrator is responsible for system-wide management, security, monitoring, and technical administration.

Administrators shall have the highest level of system access.

---

## 6.2 Administrator Permissions

Administrators shall be able to:

- Manage users
- Manage roles
- Manage permissions
- Manage barbers
- Manage owners
- Manage customers
- View appointments
- View payments
- View sales
- View invoices
- View reports
- Monitor system activity
- Review audit logs
- Manage services
- Manage reviews
- Manage rewards
- Manage system configuration

---

# 7. Administrator Financial Monitoring

Administrators shall have complete financial visibility.

They shall be able to view:

### Daily

- Total shop revenue
- Revenue per barber
- Online payments
- EFT/POS payments
- Cash payments
- Tips
- Number of completed services

### Weekly

- Total weekly revenue
- Revenue per barber
- Payment method breakdown
- Barber tips
- Completed services
- Average transaction value

### Monthly

- Total monthly revenue
- Revenue per barber
- Total tips
- Payment method breakdown
- Total services
- Customer growth
- Repeat customer activity
- Average transaction value

---

# 8. Permission Hierarchy

The general permission hierarchy shall be:

```text
Administrator
      │
      ▼
Owner
      │
      ▼
Barber
      │
      ▼
Customer