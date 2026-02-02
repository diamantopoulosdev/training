# Training API

Minimal FastAPI project using a thin `main.py` and router/service modules.

## Setup (Windows / PowerShell)

1) Create and activate a virtual environment (run from the repo root):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If `python` is not found, use the launcher:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2) Install requirements:

```powershell
pip install -r requirements.txt
```

## Run the server

```powershell
python -m uvicorn main:app --reload
```

## Run tests

Open a new PowerShell window, activate the venv again, then run pytest:

```powershell
.\.venv\Scripts\Activate.ps1
pytest
```

To stop the server, press `Ctrl+C`. To leave the venv, run `deactivate`.

## CI

GitHub Actions runs `pytest` on every pull request.

## Endpoints

- `GET /api/pms/health`
- `POST /api/pms/work-orders`

Swagger UI is available at `http://127.0.0.1:8000/docs`.
