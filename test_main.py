import pytest
from fastapi.testclient import TestClient
from main import app, Task, TaskStatus
from uuid import UUID, uuid4


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def sample_task():
    return {
        "title": "Test Task",
        "description": "This is a test task",
        "status": TaskStatus.CREATED
    }


def test_create_task(client, sample_task):
    response = client.post("/tasks/", json=sample_task)
    assert response.status_code == 200
    task = response.json()
    assert task["title"] == sample_task["title"]
    assert task["description"] == sample_task["description"]
    assert task["status"] == sample_task["status"]
    assert UUID(task["id"])  # Validate UUID format


def test_get_task(client, sample_task):
    # Create task first
    create_response = client.post("/tasks/", json=sample_task)
    task_id = create_response.json()["id"]

    # Get task
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    task = response.json()
    assert task["id"] == task_id
    assert task["title"] == sample_task["title"]


def test_get_task_not_found(client):
    response = client.get(f"/tasks/{uuid4()}")
    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"


def test_get_tasks_list(client, sample_task):
    client.post("/tasks/", json=sample_task)  # Create one task
    response = client.get("/tasks/")
    assert response.status_code == 200
    tasks = response.json()
    assert isinstance(tasks, list)
    assert len(tasks) >= 1


def test_update_task(client, sample_task):
    # Create task
    create_response = client.post("/tasks/", json=sample_task)
    task_id = create_response.json()["id"]

    # Update task
    updated_task = {
        "title": "Updated Task",
        "description": "Updated description",
        "status": TaskStatus.IN_PROGRESS
    }
    response = client.put(f"/tasks/{task_id}", json=updated_task)
    assert response.status_code == 200
    task = response.json()
    assert task["title"] == updated_task["title"]
    assert task["status"] == updated_task["status"]


def test_update_task_not_found(client, sample_task):
    response = client.put(f"/tasks/{uuid4()}", json=sample_task)
    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"


def test_delete_task(client, sample_task):
    # Create task
    create_response = client.post("/tasks/", json=sample_task)
    task_id = create_response.json()["id"]

    # Delete task
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Task deleted"

    # Verify task is deleted
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 404


def test_delete_task_not_found(client):
    response = client.delete(f"/tasks/{uuid4()}")
    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"