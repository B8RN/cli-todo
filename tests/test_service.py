import pytest

from cli_todo.errors import TaskNotFound
from cli_todo.repository import TaskRepository
from cli_todo.schemas import TaskCreate
from cli_todo.service import ListFilter, TodoService


def test_create_and_list(session):
    service = TodoService(TaskRepository(session))

    task = service.create(TaskCreate(title="  write PR  "))

    assert task.id == 1
    assert task.title == "write PR"
    assert next(iter(service.list(ListFilter()))).title == "write PR"


def test_complete_missing(session):
    service = TodoService(TaskRepository(session))

    with pytest.raises(TaskNotFound):
        service.complete(999)