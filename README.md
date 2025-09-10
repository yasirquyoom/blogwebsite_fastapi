# FastAPI Blog Project

A simple Hello World project using FastAPI.

## Requirements

- Python 3.6+
- FastAPI
- Uvicorn

## Installation

1. Clone this repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the application

```bash
uvicorn main:app --reload
```

Or you can run:

```bash
python main.py
```

## API Documentation

Once the application is running, you can access:

- API documentation: http://localhost:8000/docs
- Alternative API documentation: http://localhost:8000/redoc

## Endpoints

- `GET /`: Returns a Hello World message