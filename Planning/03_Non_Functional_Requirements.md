# SoSo The Barber
## Non-Functional Requirements

---

## 1. Introduction

Non-functional requirements define the standards and qualities that SoSo The Barber must meet in addition to providing its required functionality.

While the functional requirements describe what the system must do, the non-functional requirements describe how the system should operate.

These requirements are particularly important because SoSo The Barber will process:

- Customer information
- Authentication credentials
- Appointment information
- Payment records
- Sales information
- Barber earnings
- Customer reviews
- Loyalty information
- Business reports

The system must therefore be secure, reliable, maintainable, usable, and capable of handling the expected workload.

---

# 2. Security Requirements

## NFR-01: Secure Authentication

The system shall use Django's authentication framework to securely authenticate users.

Passwords shall never be stored as plain text.

Passwords shall be securely hashed using Django's supported password hashing mechanisms.

---

## NFR-02: Role-Based Access Control

The system shall implement role-based access control.

Users shall be assigned appropriate permissions based on their role:

- Customer
- Barber
- Owner
- Administrator

Users shall not be able to access functionality outside their assigned permissions.

---

## NFR-03: Server-Side Authorization

Security restrictions shall be enforced on the server side.

The application shall not rely solely on hiding buttons or pages from users.

A user attempting to access an unauthorized URL directly shall still be denied access.

---

## NFR-04: Secure Sessions

User sessions shall be securely managed.

Session configuration shall prevent unauthorized session access where possible.

The application shall use secure session settings in production.

---

## NFR-05: CSRF Protection

All appropriate Django forms and state-changing requests shall use Cross-Site Request Forgery protection.

---

## NFR-06: Password Reset Security

Password reset functionality shall:

- Use secure tokens.
- Expire reset links.
- Prevent reuse of expired tokens.
- Avoid exposing user passwords.

---

## NFR-07: Secret Management

Sensitive information shall not be stored directly in source code.

The following shall not be committed to GitHub:

- Database passwords
- Email passwords
- API keys
- Payment credentials
- Secret keys
- Access tokens

Sensitive configuration shall be stored using environment variables or appropriate secret-management mechanisms.

---

## NFR-08: Payment Security

The application shall avoid storing sensitive payment card information unless specifically required and supported by the selected payment provider.

Payment processing should be delegated to a trusted payment provider where appropriate.

The application shall store transaction references and payment statuses rather than unnecessary sensitive card information.

---

## NFR-09: Administrative Security

Administrative functionality shall require authenticated users with the appropriate administrative permissions.

Financial reports and payment information shall not be accessible to ordinary customers.

---

## NFR-10: Auditability

Important administrative and financial actions shall be recorded.

The system should maintain records of actions such as:

- Payment verification
- Sale approval
- Appointment approval
- Appointment rejection
- Payment recording
- Invoice generation
- Administrative changes

Where appropriate, the system should record the user and timestamp associated with the action.

---

# 3. Data Privacy Requirements

## NFR-11: Customer Privacy

Customers shall only be able to view their own private account information and history.

---

## NFR-12: Barber Privacy

Barbers shall only be able to access customer and financial information required to perform their assigned duties.

A barber shall not be able to view another barber's private earnings or financial records unless explicitly authorized.

---

## NFR-13: Administrative Data Access

Administrators shall have appropriate access to operational and financial information required to manage the business.

Administrative access shall still be controlled through authentication and permissions.

---

## NFR-14: Data Minimisation

The system shall only collect information necessary for its intended functionality.

---

# 4. Performance Requirements

## NFR-15: Page Response Time

Normal website pages should respond within an acceptable period under normal operating conditions.

The system should avoid unnecessary database queries and processing.

---

## NFR-16: Database Performance

Database queries shall be designed efficiently.

The system shall avoid unnecessary repeated database queries, particularly when displaying:

- Appointment lists
- Barber dashboards
- Customer histories
- Payment histories
- Revenue reports

---

## NFR-17: Appointment Search Performance

Searching for available barbers, services, dates, and appointment times should provide results quickly enough for normal customer use.

---

## NFR-18: Reporting Performance

Daily, weekly, and monthly revenue reports should be generated efficiently.

Large datasets should be queried using optimized database operations rather than retrieving unnecessary records into application memory.

---

# 5. Reliability Requirements

## NFR-19: Transaction Reliability

Financial transactions shall be handled carefully to prevent inconsistent records.

The system shall avoid creating duplicate sales or payment records when an operation is accidentally submitted more than once.

---

## NFR-20: Payment Failure Handling

If an online payment fails, the system shall:

- Record the appropriate payment status.
- Inform the customer.
- Prevent the transaction from being incorrectly marked as paid.
- Allow the customer to retry payment where appropriate.

---

## NFR-21: Partial Payment Handling

If only part of the required amount is received, the system shall preserve the existing payment record and calculate the remaining balance.

---

## NFR-22: Email Failure Handling

If an email cannot be delivered, the system shall not incorrectly assume that the email was successfully delivered.

The underlying transaction should remain valid while the notification failure is recorded appropriately.

---

## NFR-23: External Service Failure

If an external service becomes unavailable, such as:

- Payment provider
- Email provider
- Social media API

the website should handle the failure gracefully and display an understandable message to the user.

---

# 6. Data Integrity Requirements

## NFR-24: Appointment Integrity

The system shall prevent conflicting appointments.

A barber shall not be assigned to two overlapping confirmed appointments.

---

## NFR-25: Appointment State Integrity

The system shall prevent invalid appointment transitions.

For example, an appointment should not be marked as paid before the haircut has been completed.

---

## NFR-26: Payment Integrity

The system shall maintain accurate relationships between:

- Appointment
- Service
- Payment
- Tip
- Sale
- Customer
- Barber

---

## NFR-27: Financial Accuracy

Financial reports shall be calculated using verified and appropriately approved transactions.

Unverified or failed payments shall not be incorrectly included as completed revenue.

---

## NFR-28: Invoice Accuracy

Barber invoices shall be generated from approved financial records.

The system shall avoid including rejected, failed, or unverified transactions in official invoice calculations.

---

## NFR-29: Historical Data Preservation

Completed appointments, payments, sales, invoices, and reviews should not be unnecessarily deleted in a way that destroys important business history.

Where appropriate, records should be deactivated or archived instead of permanently deleted.

---

# 7. Usability Requirements

## NFR-30: Simple Customer Experience

The customer booking process should be easy to understand.

The primary workflow should clearly communicate:

```text
Select Service
      ↓
Select Barber
      ↓
Select Time
      ↓
Request Booking
      ↓
Barber Approval
      ↓
Receive Haircut
      ↓
Pay
      ↓
Review