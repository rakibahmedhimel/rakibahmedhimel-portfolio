# Rakib Ahmed Himel — AI Technologist Portfolio

A full-stack portfolio with an instant offline-capable public snapshot, cinematic React UI, and protected FastAPI content studio.

## Local setup

### PowerShell

```powershell
Copy-Item .env.example .env
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
python backend\scripts\seed.py
Set-Location frontend; npm install; npm run dev
```

In another terminal: `.\.venv\Scripts\Activate.ps1; uvicorn app.main:app --reload --app-dir backend`.
Open `http://localhost:5173`; admin is at `/admin`. Set a strong `ADMIN_PASSWORD` before seeding.

### macOS/Linux

```bash
cp .env.example .env
python -m venv .venv && source .venv/bin/activate
pip install -r backend/requirements.txt
python backend/scripts/seed.py
(cd frontend && npm install && npm run dev)
uvicorn app.main:app --reload --app-dir backend
```

## Production readiness and deployment

- Migrations: `alembic -c backend/alembic.ini upgrade head`
- Development seed only: `python backend/scripts/seed.py` (never run this at production startup)
- Explicitly create an admin: `python backend/scripts/create_or_reset_admin.py --email you@example.com`
- Explicitly reset one: `python backend/scripts/create_or_reset_admin.py --email you@example.com --reset-password`
- Docker reset: `docker compose exec api python scripts/create_or_reset_admin.py --email you@example.com --reset-password`
- Export from the configured database: `python backend/scripts/export_snapshot.py`
- Export from a running local API: `python backend/scripts/export_snapshot.py --api-url http://localhost:8000/api/v1/public/content`
- Tests: `pytest backend/tests` and `npm --prefix frontend test`
- Docker: copy `.env.example` to `.env`, update secrets, then `docker compose up --build`

### Required production configuration

Render root is `backend`. Build command: `pip install -r requirements.txt`. Pre-deploy command: `alembic upgrade head`. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`. Health check: `/health`. Use the same Render region for the service and PostgreSQL database.

Vercel root is `frontend`. Framework preset: Vite. Build command: `npm run build`. Output directory: `dist`. Set `VITE_API_URL=https://YOUR_RENDER_SERVICE.onrender.com/api/v1`. Replace `YOUR_VERCEL_DOMAIN` in `index.html`, `robots.txt`, and `sitemap.xml` before launch.

Backend variables:

- `DATABASE_URL`: Render PostgreSQL internal URL (`postgres://` and `postgresql://` are normalized).
- `SECRET_KEY`: fixed random value of at least 32 bytes; never rotate casually because rotation expires sessions.
- `ENVIRONMENT=production`
- `FRONTEND_ORIGINS=https://YOUR_VERCEL_DOMAIN`
- `TRUSTED_HOSTS=YOUR_RENDER_SERVICE.onrender.com`
- `MEDIA_PROVIDER=cloudinary`
- `CLOUDINARY_URL`: secret supplied by Cloudinary.
- `CLOUDINARY_FOLDER=portfolio`
- `MAX_UPLOAD_MB=10`

Frontend variable: `VITE_API_URL`. `ADMIN_EMAIL`, `ADMIN_PASSWORD`, and `DOCKER_DATABASE_URL` are local bootstrap/development conveniences and are not required by the running production API.

### Cloudinary media

Create a restricted Cloudinary environment, copy its `CLOUDINARY_URL` into Render only, and select `MEDIA_PROVIDER=cloudinary`. Uploads use UUID public IDs, validate MIME type and size server-side, return HTTPS public URLs, and delete through the backend. Secrets never enter the frontend. Local development continues to use `MEDIA_PROVIDER=local` and the Docker `uploads` volume.

### Migrations and administrator bootstrap

Run migrations before every release:

```bash
cd backend
alembic upgrade head
```

Create the first production administrator from a Render Shell after migrations:

```bash
python scripts/create_or_reset_admin.py --email YOUR_EMAIL
```

The command prompts securely for a 12+ character password. Resetting requires the explicit `--reset-password` flag. The API never creates administrators or seeds content at startup.

### Backup, restore, and rollback

- Enable Render PostgreSQL backups and take a manual snapshot before schema changes.
- Cloudinary is the durable media source; retain its asset backups/version history separately.
- Restore the database snapshot first, then redeploy the matching application version and run `alembic upgrade head`.
- Roll back application code only to a version compatible with the current schema. Use Alembic downgrade only after reviewing data-loss implications.
- Local Docker data lives in the named `database` and `uploads` volumes; do not remove those volumes during routine rebuilds.
- Docker startup runs `scripts/migrate_startup.py`. It upgrades normally and only stamps databases from the known pre-Alembic release after verifying their core tables; it never creates or seeds content.

### Pre-deployment checklist

- Replace all placeholder domains and confirm canonical, sitemap, robots, CORS, and trusted-host values.
- Provision PostgreSQL and Cloudinary; set every secret only in Render/Vercel settings.
- Run backend/frontend tests, lint, TypeScript build, clean Alembic migration, and Docker build.
- Run the administrator publish/media/article acceptance flow in staging.
- Verify ordinary refresh, offline fallback, direct routes, mobile layouts, keyboard navigation, and reduced-motion mode.
- Confirm database backups, media durability, health checks, and rollback ownership.
- Do not run `seed.py` in production.

## Replacing assets

Open Content Studio → Settings to update the resume/social values. Project imagery and profile images are URL-driven placeholders in the current editor; uploaded files are validated and exposed at `/uploads`. Replace placeholder URLs with uploaded asset URLs and run the snapshot export before deploying the frontend.

Still needed from Rakib: real profile photos, public LinkedIn URL, CV PDF, project screenshots/videos, company logo, and any confirmed public repository/demo links. No fake testimonials, metrics, or URLs are included.
