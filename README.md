# NetPulse - Hands-on 1: Network Monitoring Architecture

A layered FastAPI device-monitoring API with in-memory storage and offline-transition alerts.

## Run

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m uvicorn app.main:app --reload
```

Swagger UI: http://127.0.0.1:8000/docs

## Endpoints

- `POST /devices` (201) — Register a device
- `GET /devices` — List all devices
- `GET /devices/{device_id}` — Retrieve a device
- `PATCH /devices/{device_id}/status` — Update device status
- `GET /alerts` — List offline-transition alerts
- `GET /health` — Health check

## Error responses

- 404: Device not found
- 409: Device already exists
- 422: Invalid input

## In-memory data

Data is stored in memory only. Restarting the server clears all devices and alerts.

## Tests

```bash
.venv/bin/python -m pytest -q
```

## Architecture

- **Routes** (`app/routes/devices.py`): HTTP layer, error mapping (409, 404)
- **Service** (`app/services/device_service.py`): Business rules, offline-transition detection
- **Repository** (`app/repositories/device_repository.py`): In-memory storage, copies for safety
- **Events** (`app/events.py`): Alert creation on offline transition
- **Models** (`app/models.py`): Pydantic validation, IPv4 checking

The repository can be replaced by a database implementation later without changing service logic.
