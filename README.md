## PG Platform

A Production-grade, mobile first web application for pg owners
manage tenants, beds, rents, expenses, and daily operation

## 🚀 Purpose

PG owners struggle with:

- Tracking rent payments
- Managing vacant beds
- Knowing Profit vs expenses
- Handling Daily Operations manually.

## PG Platform solves this with:

- clean dashboard
- Accurate Financial Tracing
- Simple Mobile Friendly Workflow

## TechStack

- **Backend** :Django
- **DataBase** : Sqlite3 (local),PostgreSQL(Production)
- **Auth**: Custom User Model(mobile-number base)
- **Architecture**: Domain-driven django apps
- **Frontend**: Django Templates (Phase 1)

## 📁 Project Structure

pg_platform/
│
├── manage.py
│
├── config/ # Project configuration (NO business logic)
│ ├── **init**.py
│ ├── asgi.py
│ ├── wsgi.py
│ ├── urls.py
│ └── settings/
│ ├── **init**.py
│ ├── base.py
│ ├── local.py
│ ├── production.py
│ └── test.py
│
├── apps/ # All business apps live here
│ ├── accounts/
│ ├── properties/
│ ├── tenants/
│ ├── finance/
│ ├── operations/
│ └── dashboards/
│
├── common/ # Shared utilities
│ ├── models.py
│ ├── permissions.py
│ ├── utils.py
│ └── constants.py
│
├── templates/ # Shared templates
├── static/
├── media/
│
├── requirements/
│ ├── base.txt
│ ├── local.txt
│ └── production.txt
│
├── .env
└── README.md

## Authentication Design

### UserTypes

- **Owner**
- **Manager**

### Login

- Mobile number based

## 🧪 Local Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install django
python manage.py runserver


## 🏢 Inventory Design (Core Business Logic)

### PG Property
Name
City
PG Type
Rent Cycle

### Room
- Belongs to one PG
- Has fixed `capacity`
- Room number unique per PG

### Bed
- Belongs to a Room
- Status: VACANT / OCCUPIED / BLOCKED
- **Cannot exceed room capacity** (enforced at model level)

