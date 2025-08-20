# Task Manager API

A simple Task Manager API built with FastAPI, providing CRUD operations for tasks with UUID, title, description, and status (created, in_progress, completed).

## Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application**:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```

3. **Run tests**:
   ```bash
   pytest test_main.py
   ```

## Docker

1. **Build the Docker image**:
   ```bash
   docker build -t task-manager-api .
   ```

2. **Run the Docker container**:
   ```bash
   docker run -p 8000:8000 task-manager-api
   ```

## API Endpoints

- **POST /tasks/**: Create a new task
- **GET /tasks/{task_id}**: Get a task by ID
- **GET /tasks/**: Get all tasks
- **PUT /tasks/{task_id}**: Update a task by ID
- **DELETE /tasks/{task_id}**: Delete a task by ID

Access Swagger UI at `http://localhost:8000/docs` for interactive documentation.

## Testing

The project includes comprehensive tests using pytest, covering all CRUD operations with edge cases (e.g., task not found).