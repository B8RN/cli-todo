from collections.abc import Iterator
from dataclasses import dataclass

from .repository import TaskRepository
from .schemas import TaskCreate, TaskRead


@dataclass(frozen=True, slots=True)
class ListFilter:
    include_done: bool = True
    limit: int | None = None

class TodoService:
    def __init__(self, repo: TaskRepository) -> None:
        self.repo = repo


    def create(self, data: TaskCreate) -> TaskRead:
        task = self.repo.add(data.title)
        return TaskRead.model_validate(task)

    def list(self, flt: ListFilter) -> Iterator[TaskRead]:
        for task in self.repo.iter_tasks(flt.include_done, flt.limit):
            yield TaskRead.model_validate(task)

    def complete(self, task_id: int) -> TaskRead:
        task = self.repo.get(task_id)
        task.done = True
        return TaskRead.model_validate(task)

    def delete(self, task_id: int) -> None:
        self.repo.delete(task_id)

