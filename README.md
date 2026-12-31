# To-Do API

A RESTful API developed with **Python, FastAPI, and SQLite** to manage tasks. This project implements CRUD operations and demonstrates fundamental backend development concepts.

## Features

- Create new tasks.
- Retrieve all tasks.
- Retrieve a task by its ID.
- Update existing tasks.
- Delete tasks.
- Handle database errors and exceptions.
- Return appropriate HTTP status codes.

## Technologies Used

- Python
- FastAPI
- SQLite
- Pydantic
- Uvicorn

## Project Structure

```text
todo-api/
│
├── main.py
├── database.py
├── models.py
├── exceptions.py
├── tareas.db
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd todo-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install fastapi uvicorn
```

## Running the API

Execute the main Python file:

```bash
python main.py
```

The API will be available at:

`http://127.0.0.1:8000`

## API Documentation

FastAPI automatically generates interactive API documentation.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| POST | `/tareas` | Create a task |
| GET | `/tareas` | Retrieve all tasks |
| GET | `/tareas/{id_tarea}` | Retrieve a task by ID |
| PUT | `/tareas/{id_tarea}` | Update a task |
| DELETE | `/tareas/{id_tarea}` | Delete a task |

## Example Request

### Create a task

**POST** `/tareas`

```json
{
    "titulo": "Learn FastAPI",
    "completada": false
}
```

## HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Successful request |
| 201 | Task successfully created |
| 204 | Task successfully deleted |
| 404 | Task not found |
| 500 | Internal database error |

## Project Goals

This project was developed to practice:

- REST API development.
- CRUD operations.
- SQL database integration.
- Exception handling.
- Separation of concerns.
- Backend application structure.
- Working with HTTP methods and status codes.
