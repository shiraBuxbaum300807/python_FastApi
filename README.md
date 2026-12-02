# Task Manager API

A RESTful task management application built with Python and FastAPI, using PostgreSQL for data storage and JWT authentication for secure access.

## Overview

Task Manager API allows users to register, log in, create and manage projects, and organize tasks within their projects.

Each user can access and manage only their own projects and tasks.

## Technologies

- **Python** – Backend programming language
- **FastAPI** – REST API framework
- **PostgreSQL** – Relational database
- **SQLAlchemy** – ORM for database operations
- **Pydantic** – Data validation and serialization
- **JWT** – Authentication and authorization
- **Alembic** – Database migrations
- **Uvicorn** – ASGI server

## Features

### Authentication
- User registration
- User login
- Password hashing
- JWT access tokens
- Protected API endpoints

### Project Management
- Create a project
- View all personal projects
- View a specific project
- Update a project
- Delete a project
- Prevent deletion of projects that contain tasks

### Task Management
- Create tasks within projects
- View personal tasks
- View a specific task
- Update tasks
- Delete tasks
- Task status and priority management

### Authorization
- Users can access only their own data.
- Project and task ownership is checked before protected operations.

## Task Status

- `PENDING`
- `IN_PROGRESS`
- `COMPLETED`

## Task Priority

- `LOW`
- `MEDIUM`
- `HIGH`

## Project Structure

```text
lesson_4/
│
├── alembic/
│   └── versions/
│
├── alembic.ini
├── auth.py
├── create_db.py
├── crud.py
├── database.py
├── dependencies.py
├── enums.py
├── main.py
├── models.py
├── permissions.py
├── requirements.txt
├── schemas.py
├── security.py
├── .env
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shiraBuxbaum300807/python_FastApi.git
cd python_FastApi
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=your_postgresql_connection_string
SECRET_KEY=your_secret_key
```

Replace the values with your own database connection string and a strong secret key.

**Important:** Never upload the `.env` file or expose your secret key.

### 5. Create the database

Create a PostgreSQL database and configure its connection string in `.env`.

### 6. Run database migrations

```bash
alembic upgrade head
```

### 7. Start the application

```bash
uvicorn main:app --reload
```

## API Documentation

Once the server is running, open:

http://127.0.0.1:8000/docs

Interactive API documentation is provided by Swagger UI.

## Authentication

Protected endpoints require a valid JWT access token.

Use the Swagger **Authorize** button to authenticate and access protected endpoints.

## Database Migrations

Alembic manages database schema changes.

Create a new migration:

```bash
alembic revision --autogenerate -m "describe change"
```

Apply migrations:

```bash
alembic upgrade head
```

## Author

Developed as a Python backend project.