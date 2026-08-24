SoSo The Barber

Functional Requirements

1. Introduction

SoSo The Barber is a web-based barber shop management and e-commerce platform. The system will allow customers to browse barber services, request appointments, select barbers, receive their haircuts, make payments, leave tips, provide reviews, and participate in a loyalty programme.

The system will also provide authenticated interfaces for barbers, owners, and administrators to manage appointments, services, customers, payments, sales, invoices, and business performance.

2. Authentication and User Accounts

FR-01: Customer Registration

The system shall allow customers to create an account using:

First name

Last name

Email address

Phone number

Password

Password confirmation

Email addresses shall be unique.

FR-02: User Login

The system shall allow registered users to log in securely. Users shall be directed to functionality appropriate to their role.

FR-03: User Logout

Authenticated users shall be able to securely log out.

FR-04: Password Recovery

Users shall be able to request a password reset through email. Password reset links shall expire after a defined period.

FR-05: Role Assignment

The system shall support:

Customer

Barber

Owner

Administrator

Role-based permissions shall control access to system functionality.

3. Customer Profiles

FR-06: Customer Profile

Customers shall be able to view and update their profile information.

FR-07: Customer History

The system shall maintain a customer's:

Appointment history

Haircut history

Purchase history

Payment history

Review history

Reward history

FR-08: Rebooking

Customers shall be able to select a previous service and use it to make a new booking.

4. Services and Hairstyles

FR-09: Service Catalogue

Customers shall be able to browse available barber services.

Each service shall contain:

Name

Description

Price

Estimated duration

Category

Image

Availability status

FR-10: Service Categories

Services shall be organised into categories such as:

Fades

Haircuts

Beard services

Kids

Styling

Grooming

FR-11: Search

Customers shall be able to search for services and hairstyles.

FR-12: Filtering

Customers shall be able to filter services by appropriate categories and criteria.

5. Appointment Requests

FR-13: Select Service

Customers shall be able to select the hairstyle or barber service they want.

FR-14: Select Barber

Customers shall be able to select their preferred available barber.

FR-15: Select Date and Time

Customers shall be able to request an available appointment date and time.

FR-16: Booking Request

The customer shall submit a booking request rather than immediately receiving a confirmed appointment.

FR-17: Barber Notification

The assigned barber shall receive a notification when a new booking request is submitted.

FR-18: Barber Approval

The barber shall be able to:

Approve the appointment

Reject the appointment

FR-19: Booking Confirmation

An appointment shall only become confirmed after the barber approves the booking request. The customer shall be notified of the decision.

FR-20: Double Booking Prevention

The system shall prevent two customers from being assigned to the same barber during an unavailable time period.

FR-21: Appointment Status

Appointments shall support:

Pending Approval

Approved

Rejected

In Progress

Completed

Cancelled

No Show

Payment Pending

Payment Submitted

Payment Approved

Payment Partially Paid

6. Barber Dashboard

FR-22: Barber Login

Barbers shall have authenticated accounts.

FR-23: Barber Schedule

Barbers shall be able to view their daily and upcoming appointments.

FR-24: Appointment Details

Barbers shall be able to view relevant customer and appointment information for their assigned appointments.

FR-25: Complete Haircut

After completing a service, the barber shall be able to mark the appointment as completed.

FR-26: Walk-In Customers

Barbers shall be able to record customers who arrive without appointments. The record shall include:

Customer

Service

Barber

Date

Time

Price

FR-27: Haircut Records

The system shall create a record of completed services.

7. Payment Workflow

FR-28: Payment Restriction

Customers shall not be able to pay before receiving their haircut. Payment functionality shall remain unavailable until the barber marks the service as completed.

FR-29: Payment Availability

Once the haircut is marked as completed, the customer shall receive access to the payment/checkout interface.

FR-30: Payment Amount

The system shall display the amount owed for the completed service.

FR-31: Multiple Payment Methods

The system shall support:

Website/online payment

EFT/POS machine

Cash

FR-32: Online Payment

Customers shall be able to make payment through the website using a supported payment provider.

FR-33: EFT/POS Payment

Barbers shall be able to record a payment made using an EFT or POS/payment machine. The barber shall be able to enter:

Amount

Payment reference

Date

Time

FR-34: Cash Payment

Barbers shall be able to record cash payments. The system shall record:

Amount due

Amount received

Change

Date

Time

FR-35: Partial Payment

The system shall support partial payments and calculate the remaining balance.

FR-36: Payment Status

Payments shall support:

Pending

Submitted

Successful

Partial

Failed

Refunded

FR-37: Payment Verification

The system shall maintain a separate payment verification status:

Unverified

Verified

Rejected

FR-38: Barber Payment Approval

Barbers shall be able to verify payments associated with their completed services.

FR-39: Payment Audit Trail

The system shall record:

Payment method

Amount

Date

Time

Reference

Payment status

Verification status

Barber who recorded the payment

Barber who verified the payment

8. Tips

FR-40: Customer Tips

Customers shall have the option to leave a tip after their haircut.

FR-41: Tip Amount

Customers shall be able to select:

No tip

Preset tip amounts

Custom tip amount

FR-42: Separate Tip Recording

Tips shall be stored separately from the service price.

Example:

Service:       R250.00
Tip:            R50.00
----------------------
Total:         R300.00

FR-43: Barber Tip Reporting

The system shall track tips received by individual barbers.

9. Payment Confirmation

FR-44: Payment Confirmation

Once payment has been successfully verified, the customer shall receive confirmation.

FR-45: Email Confirmation

The system shall send a payment confirmation email containing:

Customer name

Service

Barber

Amount

Tip

Total

Payment method

Payment date

Payment status

FR-46: In-App Notification

The customer shall also receive an in-application notification where supported.

10. Shopping Cart and Checkout

FR-47: Add Service to Cart

Customers shall be able to add services to their cart.

FR-48: View Cart

Customers shall be able to view selected services and prices.

FR-49: Remove Service

Customers shall be able to remove services from their cart.

FR-50: Session-Based Cart

The application shall use sessions to maintain a customer's cart while browsing.

FR-51: Booking Checkout

The initial checkout process shall create a booking request rather than a payment transaction.

FR-52: Post-Service Checkout

After the haircut has been completed, the customer shall be able to access the payment checkout.

11. Sales

FR-53: Sale Creation

A completed and verified payment shall create or update the associated sales record.

FR-54: Sale Approval

Sales shall be subject to the appropriate approval process before being included in official barber financial reporting.

FR-55: Sales History

The system shall maintain historical sales records.

12. Owner Management

FR-56: Barber Management

The owner shall be able to:

Add barbers

Edit barber information

Deactivate barber accounts

View barber performance

FR-57: Customer Management

The owner shall be able to view customer information and relevant activity.

FR-58: Service Management

The owner shall be able to:

Add services

Edit services

Remove services

Set prices

Add images

Manage categories

Activate/deactivate services

FR-59: Promotion Management

The owner shall be able to create and manage promotions.

13. Administrator Monitoring

FR-60: Barber Activity Monitoring

Administrators shall be able to view:

Appointments

Completed haircuts

Sales

Payments

Tips

Customers

Performance

FR-61: Payment Monitoring

Administrators shall be able to view every payment transaction.

FR-62: Payment Method Monitoring

Administrators shall be able to distinguish between:

Online payments

EFT/POS payments

Cash payments

FR-63: Payment Filtering

Administrators shall be able to filter payments by:

Barber

Customer

Date

Payment method

Payment status

Verification status

14. Revenue Reporting

FR-64: Daily Barber Revenue

Administrators shall be able to determine how much revenue each barber generated during a particular day.

FR-65: Weekly Barber Revenue

Administrators shall be able to determine how much revenue each barber generated during a particular week.

FR-66: Monthly Barber Revenue

Administrators shall be able to determine how much revenue each barber generated during a particular month.

FR-67: Custom Revenue Reports

Administrators shall be able to specify a custom date range.

FR-68: Shop Revenue

Administrators shall be able to view total shop revenue.

FR-69: Revenue Breakdown

Revenue reports shall distinguish between:

Service revenue

Tips

Online payments

EFT/POS payments

Cash payments

FR-70: Barber Comparison

Administrators shall be able to compare revenue generated by different barbers.

15. Barber Performance

FR-71: Performance Metrics

Administrators shall be able to view:

Total appointments

Completed haircuts

Cancelled appointments

No-shows

Revenue

Tips

Average service value

Customer ratings

Repeat customers

FR-72: Barber Earnings

Barbers shall be able to view their own earnings. They shall not be able to view the earnings or financial information of other barbers.

16. Barber Invoices

FR-73: Monthly Barber Invoice

The system shall allow the owner/administrator to generate monthly invoices for individual barbers.

FR-74: Invoice Information

Invoices shall contain:

Barber

Invoice number

Invoice period

Approved services

Approved sales

Revenue

Commission

Tips where applicable

Deductions where applicable

Amount payable

FR-75: Invoice History

Barbers shall be able to view their own invoice history. Owners and administrators shall be able to view invoices for all barbers.

FR-76: Invoice Export

Invoices shall be available in a printable/PDF format.

17. Loyalty and Rewards

FR-77: Loyalty Account

Each customer shall have a loyalty account.

FR-78: Reward Points

Customers shall earn points according to configurable rules.

FR-79: Verified Payment Requirement

Loyalty points shall only be awarded after payment has been successfully verified.

FR-80: Membership Levels

The system shall support configurable loyalty levels such as:

Bronze

Silver

Gold

Platinum

FR-81: Reward Redemption

Customers shall be able to redeem eligible rewards.

FR-82: Loyalty History

Customers shall be able to view:

Points earned

Points redeemed

Dates

Reasons

Related transactions

18. Reviews and Ratings

FR-83: Five-Star Ratings

Customers shall be able to rate completed services from one to five stars.

FR-84: Written Reviews

Customers shall be able to leave written reviews.

FR-85: Verified Reviews

Reviews associated with completed purchases shall be identified as verified.

FR-86: Barber Ratings

Customers shall be able to rate the barber who performed their service.

FR-87: Review Management

The owner/administrator shall be able to manage and moderate reviews.

19. Social Media

FR-88: Social Media Links

The website shall display links to official social media pages, including where applicable:

Facebook

Instagram

TikTok

X

YouTube

WhatsApp

FR-89: Social Media Content

The website shall be capable of displaying recent social media content where supported by the relevant platform's API or embedding functionality.

FR-90: Social Media Administration

The owner/administrator shall be able to configure the shop's social media links.

20. Notifications

FR-91: Booking Notifications

The system shall notify the barber when a customer submits a booking request.

FR-92: Booking Decision Notification

The customer shall be notified when a barber approves or rejects a booking.

FR-93: Appointment Reminder

The system shall provide appointment reminders.

FR-94: Payment Notification

The customer shall be notified when payment becomes available.

FR-95: Payment Confirmation

The customer shall receive a notification after payment has been verified.

FR-96: Reward Notifications

Customers may receive notifications when they earn rewards or reach a new membership level.

21. RESTful API

FR-97: API Authentication

The REST API shall require authentication for protected functionality.

FR-98: API Resources

The API shall support resources including:

/api/auth/
/api/users/
/api/services/
/api/barbers/
/api/appointments/
/api/orders/
/api/payments/
/api/reviews/
/api/rewards/
/api/invoices/

FR-99: API Authorization

API access shall be controlled according to the user's role.

Customers shall not be able to access administrative endpoints. Barbers shall only be able to access their permitted resources. Administrators shall have appropriate elevated access.

22. Mobile Application Support

FR-100: Mobile API Integration

The Django backend shall provide the API functionality required for the future SoSo The Barber mobile application.

The application will use the same central customer, appointment, payment, loyalty, and review data.

23. Data Integrity

FR-101: Transaction Relationships

The system shall maintain relationships between:

Customers

Barbers

Services

Appointments

Haircut records

Payments

Sales

Tips

Reviews

Rewards

Invoices

FR-102: Financial Integrity

The system shall prevent invalid financial records and maintain an auditable history of payment-related actions.

FR-103: Appointment Integrity

The system shall prevent conflicting appointments and invalid appointment states.

24. Access Control

FR-104: Customer Access

Customers shall only be able to access their own:

Profile

Appointments

Orders

Payments

Reviews

Rewards

History

FR-105: Barber Access

Barbers shall only be able to access information relevant to their assigned work.

FR-106: Owner Access

Owners shall have access to business management functionality.

FR-107: Administrator Access

Administrators shall have appropriate system-wide operational and financial visibility.

FR-108: Permission Enforcement

Permissions shall be enforced on the server side using Django authentication, groups, and permissions.

25. Reporting and Export

FR-109: Financial Reports

The system shall generate financial reports for:

Daily revenue

Weekly revenue

Monthly revenue

Custom date ranges

FR-110: Barber Reports

The system shall generate reports for individual barber performance.

FR-111: Payment Reports

The system shall generate reports showing payment methods, payment status, and verification status.

FR-112: Report Export

Reports shall support export to appropriate formats such as:

PDF

CSV

Excel

26. Future Functionality

The architecture should allow future implementation of:

Multiple barber shop branches

Product sales

Gift cards

Subscriptions

Customer referrals

SMS notifications

Push notifications

Advanced analytics

Additional payment providers

Full mobile application

Multi-shop/SaaS functionality

These features are considered future enhancements unless specifically included in the current implementation scope.