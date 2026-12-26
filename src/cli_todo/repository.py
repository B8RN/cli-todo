from collections.abc import Iterator

from sqlalchemy import select
from sqlalchemy.orm import Session

from .errors import TaskNotFound
from .models import Task


class TaskRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, title: str) -> Task:
        task = Task(title=title)
        self.session.add(task)
        self.session.flush()
        return task

    def get(self, task_id: int) -> Task:
        task = self.session.get(Task, task_id)
        if task is None:
            raise TaskNotFound(f"task {task_id} not found")
        return task

    def iter_tasks(
        self,
        include_done: bool = True,
        limit: int | None = None,
    ) -> Iterator[Task]:
        stmt = select(Task).order_by(Task.id)
        if not include_done:
            stmt = stmt.where(Task.done.is_(False))
        if limit is not None:
            stmt = stmt.limit(limit)
        yield from self.session.scalars(stmt)

    def delete(self, task_id: int) -> None:
        task = self.get(task_id)
        self.session.delete(task)