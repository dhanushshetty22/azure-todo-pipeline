
import pytest
import todo
from task_operations import delete_task, mark_completed


@pytest.fixture(autouse=True)
def reset_tasks():
    todo.tasks.clear()
    todo.completed_tasks.clear()


def test_add_task():
    assert todo.add_task("Study Python") == "Task added successfully"
    assert todo.tasks == ["Study Python"]


def test_add_empty_task():
    assert todo.add_task("   ") == "Task cannot be empty"


def test_view_tasks():
    todo.add_task("Study Python")
    assert todo.view_tasks() == ["Study Python"]


def test_delete_task():
    todo.add_task("Study Python")
    result = delete_task(todo.tasks, todo.completed_tasks, 1)
    assert result == "Deleted task: Study Python"
    assert todo.tasks == []


def test_delete_invalid_task():
    result = delete_task(todo.tasks, todo.completed_tasks, 1)
    assert result == "Invalid task number"


def test_mark_completed():
    todo.add_task("Study Python")
    result = mark_completed(todo.tasks, todo.completed_tasks, 1)
    assert result == "Task completed: Study Python"
    assert 0 in todo.completed_tasks


def test_mark_completed_twice():
    todo.add_task("Study Python")
    mark_completed(todo.tasks, todo.completed_tasks, 1)
    result = mark_completed(todo.tasks, todo.completed_tasks, 1)
    assert result == "Task is already completed"


def test_mark_invalid_task():
    result = mark_completed(todo.tasks, todo.completed_tasks, 1)
    assert result == "Invalid task number"
