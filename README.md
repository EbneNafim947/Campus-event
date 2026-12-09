# Campus Event

A Django website for finding accessible campus events and requesting adjustments (CMS22202 group project).

## Run it
```
python -m venv .venv
.venv\Scripts\activate        # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python manage.py migrate
python manage.py seed           # demo data
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/ . Demo logins: `student` and `organiser`, password `Demo-pass-123`. Admin at /admin/.

## Features
- Search and filter events by accessibility features
- Event detail pages
- Sign up / log in
- Students request adjustments (no medical details required)
- Organisers approve or decline requests; students see the status
- Admin for managing events and features

## Tests
`python manage.py test` (also runs on GitHub Actions)

## Team
- Dip Mondal ([@Dipmondal01](https://github.com/Dipmondal01)) - developer
- shifatakondo ([@shifatakondo](https://github.com/shifatakondo)) - tester
