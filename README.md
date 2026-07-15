# Recipe Box API

A small FastAPI service for storing and retrieving recipes (in-memory storage).

## Setup

```bash
python -m venv venv
source venv/bin/activate       # Mac/Linux
venv\Scripts\activate          # Windows

pip install -r requirements.txt
```

## Running the app

```bash
uvicorn app.main:app --reload
```

The API will be available at http://127.0.0.1:8000, with interactive docs at http://127.0.0.1:8000/docs.

## Running tests

```bash
pytest
```

## Endpoints

| Method | Path              | Description          |
|--------|-------------------|----------------------|
| GET    | /recipes          | List all recipes     |
| GET    | /recipes/{id}     | Get a single recipe  |
| POST   | /recipes          | Create a recipe      |
| PUT    | /recipes/{id}     | Update a recipe      |
| DELETE | /recipes/{id}     | Delete a recipe      |
