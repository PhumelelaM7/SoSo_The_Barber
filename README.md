# SoSo The Barber

SoSo The Barber is not hosted live yet.

This project is listed on [MostOdd Software Solutions Projects](https://mostodd.pythonanywhere.com/projects/).

SoSo The Barber is a Django web app for running a barber shop. Customers browse services and request appointments online, barbers approve and manage their bookings and working hours, and the owner manages the business from one dashboard.

The full plan for the project lives in the [`Planning/`](Planning/) folder. This README describes what is built today.

## Features that work

**Public site**
- Home page with the active services and store locations
- Service catalogue grouped by category, with search and a category filter
- Store locations page with a map link for each shop

**Accounts**
- Customer sign up (first name, last name, email, phone, password). Email must be unique. The phone number is saved to the customer profile and the account always gets the Customer role.
- Login sends each user to their own dashboard. Logout uses POST.
- Customer, Barber and Owner roles. Every user is kept in the matching Django group (`Customer`, `Barber`, `Owner`) automatically.
- Customers can update their own details.

**Customers**
- Book an appointment: pick a location, service, barber and date, then choose one of the free time slots
- Bookings start as Pending until the barber approves them
- See upcoming appointments and history, cancel an open appointment, and "Book again" from a past one

**Barbers**
- Dashboard with booking requests waiting for approval and upcoming approved work
- Approve or reject requests, and mark an appointment completed on or after its date
- Manage their own schedule: working days, hours and location

**Owner**
- Dashboard with counts (pending, today, completed, customers, barbers, services, locations) and today's appointments
- All appointments with a status filter
- Add, edit and deactivate services (with optional image), locations and barbers
- Customer list
- Full Django admin for everything else, including service categories

**Booking rules**
- Free slots come from the barber's schedule for that location and day, in 15 minute steps
- The shop is open Monday to Saturday, 08:00 to 18:00, and closed on Sunday. A service must finish by the end of the barber's shift
- Pending and approved appointments block their time. Rejected and cancelled ones free it.
- A barber cannot be booked at two locations at the same time
- Times that have already passed today are not offered
- The slot is checked again when the booking is saved, so two customers cannot take the same time

**Access control**
- Every page checks the role on the server. Visitors are sent to login, and the wrong role gets a 403 page.
- Customers only see their own appointments and barbers only see and change their own.

## Tech stack

- Python and Django 6.1
- MariaDB in production (through `mysqlclient`), SQLite for local development
- Django templates with one plain CSS file (`static/css/style.css`), no front end framework or JavaScript build
- Pillow for service images, python-dotenv for settings

## Getting started (SQLite, quickest)

```bash
git clone https://github.com/<your-account>/SoSo_The_Barber.git
cd SoSo_The_Barber
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # Windows: copy .env.example .env
```

Make sure `.env` has `DB_ENGINE=sqlite`, then:

```bash
python manage.py migrate
python manage.py setup_roles
python manage.py seed_demo        # optional sample data, see below
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Using MariaDB

1. Create a database and user in MariaDB.
2. Install the MariaDB client libraries for your system, then:

   ```bash
   pip install -r requirements-mariadb.txt
   ```

3. In `.env` set `DB_ENGINE=mariadb` and fill in `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` and `DB_PORT`.
4. Run `python manage.py migrate` and `python manage.py setup_roles`.

MariaDB is the default when `DB_ENGINE` is not set.

## Environment variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `SECRET_KEY` | none | Required when `DEBUG` is off. A local only key is used while `DEBUG` is on. |
| `DEBUG` | `True` | Set to `False` in production. |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1` | Comma separated host names. |
| `DB_ENGINE` | `mariadb` | `mariadb` or `sqlite`. |
| `SQLITE_NAME` | `db.sqlite3` | SQLite file name, relative to the project folder. |
| `DB_NAME`, `DB_USER`, `DB_PASSWORD` | none | MariaDB connection. |
| `DB_HOST`, `DB_PORT` | `127.0.0.1`, `3306` | MariaDB connection. |
| `DEMO_PASSWORD` | none | Optional password for `seed_demo`. |

See `.env.example`. Never commit your real `.env`.

## Shop data and test logins

`python manage.py seed_demo` loads the shop data:

- Two branches: Langa Junction (Shop 12, 12 Sandile Rd, Langa) and Cape Town CBD (55 Plein Street)
- The 20 services and prices, in four categories: Cuts & Shaves, Kids & Specials, Beard & Grooming, Extras
- `demo_owner` (Owner Soso M., also a Django admin superuser)
- `demo_barber` (Soso M., lead barber at Langa Junction), `siya_barber` (Siya Ndlovu, Langa Junction) and `lunga_barber` (Lunga Mthembu, 55 Plein Street), each working Monday to Saturday 08:00 to 18:00
- `demo_customer` (Customer Thabo Mokoena)

The test logins share one password. Pass it with `--password`, or set `DEMO_PASSWORD`. If you give neither, a random password is generated and printed once. Running the command again is safe and resets the test login passwords. Only use it on a development database.

To create your own owner account instead, run `python manage.py createsuperuser` and set the role to Owner in the admin.

## Running the tests

```bash
python manage.py test
```

The tests cover free slot calculation, the booking flow, cancelling, barber approve, reject and complete, schedule management, role access on every dashboard and management page, registration and the customer profile, owner management of barbers, services and locations, and the shop data command.

## Project structure

```text
SoSo_The_Barber/
├── manage.py
├── requirements.txt            core packages (SQLite ready)
├── requirements-mariadb.txt    adds mysqlclient for MariaDB
├── .env.example
├── Planning/                   vision, requirements, roles, database, UI and workflow docs
├── soso_barber/                settings and root URLs
├── accounts/                   users, roles, profiles, dashboards, owner barber and customer pages
│   └── management/commands/    setup_roles, seed_demo
├── appointments/               schedules, appointments, slot logic (services.py), booking and barber pages
├── services/                   service catalogue and owner service pages
├── locations/                  store locations and owner location pages
├── website/                    public home page
├── templates/                  base.html, shared form and table includes, 403 page
└── static/css/style.css        the single site stylesheet
```

## Not built yet

These are in the Planning docs but are not part of this version:

- Payments, checkout, tips, sales, invoices and financial reports
- Reviews and ratings, loyalty points and rewards, promotions
- Email and in app notifications (for example when a booking is approved)
- Password reset by email
- Walk in customers and separate haircut records
- In Progress, No Show and payment related appointment statuses
- Barber performance stats, an Administrator role separate from the owner, audit log
- REST API, mobile app, social media links, Docker setup
