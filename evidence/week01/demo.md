# Week 01 Demo (10 minutes)

## 0:00-1:00 Start the server

```powershell
uvicorn main:app --reload
```

## 1:00-2:00 Open Swagger UI

Open `http://127.0.0.1:8000/docs` in the browser.

## 2:00-3:00 Call health endpoint

In Swagger UI, expand `GET /api/pms/health`, click "Try it out", then "Execute".

Expected response:

```json
{"status":"ok","app_name":"training-api","environment":"local","version":"0.1.0"}
```

## 3:00-6:00 Call work-orders (valid + invalid)

Valid request example in Swagger UI:

```json
{"title":"Fix conveyor","asset_id":101,"priority":2,"description":"Motor noise"}
```

Invalid request example (priority out of range):

```json
{"title":"Bad priority","asset_id":101,"priority":99}
```

Confirm the invalid request returns HTTP 422.

## 6:00-8:00 Run tests

```powershell
pytest
```

## 8:00-10:00 Show CI

Open the PR on GitHub and show the Actions check running `pytest` on the pull request.
