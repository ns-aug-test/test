# test

Minimal FastAPI backend exposing GET, POST, and DELETE endpoints for an in-memory
collection of items.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

Interactive docs at <http://localhost:8000/docs>.

## Endpoints

| Method | Path              | Description                  |
| ------ | ----------------- | ---------------------------- |
| GET    | `/health`         | Liveness probe               |
| GET    | `/items`          | List all items               |
| GET    | `/items/{id}`     | Fetch a single item by id    |
| POST   | `/items`          | Create an item               |
| DELETE | `/items/{id}`     | Delete an item by id         |

## Tests

```bash
pytest
```
