# Expense Tracker

A small Django app to record and review daily expenses.

## Features
- Add, edit and delete expenses
- Filter by category with a running total
- Django admin support
- Unit tests

## Setup
Requires Python 3.12 or newer.

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Tests
```bash
python manage.py test
```

## Environment variables
The defaults are for local development only. In production set `SECRET_KEY`, `DEBUG=False` and `ALLOWED_HOSTS`.
