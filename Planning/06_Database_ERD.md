# SoSo The Barber
## Database Entity Relationship Design

---

## 1. Purpose

This document defines the Entity Relationship Diagram (ERD) structure for the SoSo The Barber application.

The ERD translates the requirements and database design into clearly defined relationships between the application's entities.

This document will be used as the reference when creating the Django models.

---

# 2. Core Entity Structure

The core structure of the application is:

```text
User
 │
 ├────────────── Barber
 │
 └────────────── Customer