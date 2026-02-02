# Training API

Minimal FastAPI project using a thin `main.py` and router/service modules.

## Setup (Windows / PowerShell)

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install requirements:

```powershell
pip install -r requirements.txt
```

Run the server:

```powershell
uvicorn main:app --reload
```

Run tests (pytest will be added in PR2):

```powershell
pytest
```

## Endpoints

- `GET /api/pms/health`
- `POST /api/pms/work-orders`

Swagger UI is available at `/docs`.