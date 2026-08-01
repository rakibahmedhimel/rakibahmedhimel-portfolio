# Backend

FastAPI API with SQLAlchemy 2, JWT access/refresh tokens, Argon2 hashing, rate-limited auth/contact endpoints, validated uploads, and admin-only CRUD.

Run from the repository root:

```powershell
pip install -r backend\requirements.txt
python backend\scripts\seed.py
uvicorn app.main:app --reload --app-dir backend
pytest backend\tests
```

Interactive API documentation is at `/api/docs`. No registration or privilege-promotion endpoint exists.

Changing `.env` does not rewrite an existing database user. Run `python scripts/create_or_reset_admin.py --email you@example.com --reset-password` from `backend/`, or `docker compose exec api python scripts/create_or_reset_admin.py --email you@example.com --reset-password`. The command securely prompts for the password and never prints it.
