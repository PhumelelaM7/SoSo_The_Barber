# SoSo The Barber
## Application Workflows

---

# 1. Purpose

This document defines the major workflows used by the SoSo The Barber application.

The workflows describe how information moves through the system from the moment an action begins until the action is completed.

The workflows will be used when implementing:

- Django models
- Views
- Forms
- URLs
- Templates
- Authentication
- Permissions
- Notifications
- Email
- Payments
- Reporting
- Loyalty
- Reviews
- Invoicing
- API integrations

---

# 2. Core Application Lifecycle

The overall customer lifecycle is:

```text
Customer registers
        ↓
Customer browses services
        ↓
Customer selects service
        ↓
Customer selects barber
        ↓
Customer selects date/time
        ↓
Customer submits booking request
        ↓
Barber receives notification
        ↓
Barber approves/rejects
        ↓
Customer receives notification
        ↓
Customer attends appointment
        ↓
Barber starts haircut
        ↓
Barber completes haircut
        ↓
Checkout becomes available
        ↓
Customer selects payment method
        ↓
Payment is received
        ↓
Barber verifies payment when required
        ↓
Sale is finalized
        ↓
Receipt/email sent
        ↓
Customer leaves review
        ↓
Customer earns loyalty points