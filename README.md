# CS3620 Personal Budget Tracker

Author: Brock Holmes

## Description

A full-stack personal budget tracking web application built
with Python and Django for the CS 3620 final project.

Users can manage their income, expenses, monthly budgets,
and savings goals through a simple web dashboard.

## Features

- User registration and authentication
- Personal financial dashboard
- Add, edit, and delete transactions
- Transaction search and filtering
- Monthly spending limits
- Savings goal tracking
- Chart.js spending charts
- Sample financial data
- User-specific database records

## Technologies

- Python
- Django
- SQLite
- HTML and CSS
- Bootstrap
- Chart.js

## Installation

1. Clone this repository.
2. Create a virtual environment:

       python -m venv .venv

3. Activate the environment on Windows:

       .venv\Scripts\activate

4. Install dependencies:

       pip install -r requirements.txt

5. Apply database migrations:

       python manage.py migrate

6. Start the application:

       python manage.py runserver

7. Open http://127.0.0.1:8000/

Register an account and select Load Sample Data to try
the application's features.

Bootstrap and Chart.js require an internet connection.

## Testing

Run the automated tests:

    python manage.py test

## Project Purpose

This project demonstrates Django models, views, templates,
forms, URL routing, authentication, database operations,
and frontend development.

This is a local educational application and does not
connect to real bank accounts.