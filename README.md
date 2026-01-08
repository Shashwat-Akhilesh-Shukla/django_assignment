# Django Healthcare Backend

This project implements a simple healthcare backend using Django, Django REST Framework, and PostgreSQL. It includes JWT auth (SimpleJWT) and endpoints to manage patients, doctors, and patient-doctor mappings.

Setup (local):

1. Create virtual env and install dependencies

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and update DB credentials.

3. Run migrations and start server

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

API endpoints:

- `POST /api/auth/register/` - Register user
- `POST /api/auth/login/` - Obtain JWT token (username & password)
- Patient endpoints: CRUD at `/api/patients/` (authenticated)
- Doctor endpoints: CRUD at `/api/doctors/` (authenticated)
- Mapping endpoints: assign/list/delete at `/api/mappings/` and `/api/mappings/patient/<patient_id>/`
