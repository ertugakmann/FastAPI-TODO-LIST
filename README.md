# FastAPI Task Manager API

A simple REST API built with FastAPI that allows users to create, view, update, and delete tasks.

This project was created to practice backend development with Python and to learn the fundamentals of:

- REST API design
- CRUD operations
- Request and response validation
- Error handling in backend services

---

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn

---

## Architecture

```text
Client (Postman / Browser)
        ↓
     FastAPI
        ↓
 In-memory Task List
```

The API currently stores tasks in memory using a Python list. Data will be lost when the server restarts.

---

## Project Structure

```text
project/
│
├── main.py
├── models.py
├── requirements.txt
└── README.md
```

- main.py – FastAPI application and routes
- models.py – Pydantic model for tasks
- requirements.txt – project dependencies

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/fastapi-task-manager-api.git
cd fastapi-task-manager-api
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Server

Start the API server:

```bash
uvicorn main:app --reload
```

The server will run at:

```
http://127.0.0.1:8000
```

---

## API Documentation

FastAPI automatically generates interactive documentation.

Swagger UI:

```
http://127.0.0.1:8000/docs
```

Alternative documentation:

```
http://127.0.0.1:8000/redoc
```

---

## API Endpoints

| Method | Endpoint         | Description         |
| ------ | ---------------- | ------------------- |
| GET    | /                | API welcome message |
| POST   | /tasks           | Create a new task   |
| GET    | /tasks           | List tasks          |
| GET    | /tasks/{task_id} | Get a specific task |
| PUT    | /tasks/{task_id} | Update a task       |
| DELETE | /tasks/{task_id} | Delete a task       |

---

## Example Task Object

```json
{
  "title": "Study FastAPI",
  "description": "Practice backend development",
  "completed": false
}
```

---

## Current Limitations

- Tasks are stored in memory
- Data is lost when the server restarts
- No authentication system
- No database integration

---

## Future Improvements

Possible improvements for the project:

- Add PostgreSQL database support
- Add user authentication using JWT
- Add pagination for task listing
- Add filtering and search functionality
- Add task creation timestamps

---

## Purpose of the Project

This project is part of my learning process in backend development using Python and FastAPI.

The goal is to practice building backend services and understand core backend concepts such as API design, request handling, and data validation.
