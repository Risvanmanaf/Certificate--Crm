# Cybnix CRM Deployment

This project deploys as one FastAPI service that serves:

- React CRM frontend at `/`
- Backend API at `/api`
- Health check at `/health`

## Local Development

The easiest way to run the CRM locally is the one-command launcher:

```powershell
cd c:\certifates
.\start-crm.bat
```

The launcher builds the frontend, starts the backend, chooses a free localhost port, and prints the browser link.
    
Manual development mode uses two terminals.

Terminal 1:

```powershell
cd c:\certifates\backend
.\venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Terminal 2:

```powershell
cd c:\certifates\frontend
npm.cmd install
npm.cmd run dev -- --host 127.0.0.1 --port 5173
```

Open:S

```text
http://127.0.0.1:5173/#offers
```

## Production Without Docker

Build the frontend:

```powershell
cd c:\certifates\frontend
npm.cmd install
npm.cmd run build
```

Run the backend from the project backend folder:

```powershell
cd c:\certifates\backend
.\venv\Scripts\python.exe -m pip install -r requirements.txt
$env:FRONTEND_DIST_DIR="c:\certifates\frontend\dist"
$env:STORAGE_DIR="c:\certifates\backend\storage"
$env:DATABASE_URL="sqlite:///c:\certifates\backend\storage\certificates.db"
.\venv\Scripts\python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Open:

```text
http://server-ip:8000
```

## Production With Docker

Optionally create `.env` from the example:

```powershell
copy .env.example .env
```

Edit `.env` and change `SECRET_KEY`. If you skip this step, Docker Compose uses safe path defaults, but you should still set a real secret before public deployment.

Build and start:

```powershell
docker compose up --build -d
```

Open:

```text
http://server-ip:8000
```

Check health:

```powershell
docker compose ps
curl http://server-ip:8000/health
```

Stop:

```powershell
docker compose down
```

Data is stored in the `crm_storage` Docker volume, including the SQLite database and generated certificates.

## Environment Variables

| Name | Purpose |
| --- | --- |
| `SECRET_KEY` | App secret. Change for production. |
| `DATABASE_URL` | SQLAlchemy database URL. Defaults to SQLite. |
| `STORAGE_DIR` | Generated certificate, QR, and upload storage. |
| `FRONTEND_DIST_DIR` | Built React `dist` folder served by FastAPI. |
| `CORS_ORIGINS` | `*` or comma-separated frontend origins. |
| `FIREBASE_ENABLED` | Set `true` to initialize Firebase Admin support. |
| `FIREBASE_PROJECT_ID` | Firebase project id for Firestore/Realtime Database. |
| `FIREBASE_CREDENTIALS_PATH` | Path to a Firebase service account JSON file. |
| `FIREBASE_CREDENTIALS_JSON` | Service account JSON as an environment variable. |
| `FIREBASE_DATABASE_URL` | Realtime Database URL, if using Firebase Realtime Database. |

## Notes

- In development, Vite proxies `/api` to `http://127.0.0.1:8000`.
- In production, React calls `/api` on the same host, so no hardcoded localhost URL is required.
- For a custom domain, point your reverse proxy to port `8000`.
