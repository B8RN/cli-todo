from collections.abc import Callable
from functools import wraps

import typer

from .config import settings
from .db import init_db, session_scope
from .errors import ToDoError
from .logging_config import configure_logging, get_logger
from .repository import TaskRepository
from .schemas import TaskCreate
from .service import ListFilter, TodoService

logger = get_logger(__name__)
app = typer.Typer(help="Production-ish ToDo CLI")


def handle_errors[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
    @wraps(fn)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        try:
            return fn(*args, **kwargs)
        except ToDoError as exc:
            logger.error(str(exc))
            raise typer.Exit(code=1)

    return wrapper
def _service(session) -> TodoService:
    return TodoService(TaskRepository(session))

@app.callback()
def main_callback() -> None:
    configure_logging(settings.log_level)
    init_db()


@app.command()
@handle_errors
def add(title: str = typer.Argument(..., help='Task title')) -> None:
    with session_scope() as session:
        task = _service(session).create(TaskCreate(title=title))
        typer.echo(f"created #{task.id}: {task.title}")

@app.command('list')
@handle_errors
def list_tasks(
    include_done: bool = typer.Option(
        True,
        "--include-done/--open-only",
        help='Show all tasks or only open',
    ),
    limit: int | None = typer.Option(None, min=1),
) -> None:
    with session_scope() as session:
        tasks = list(
            _service(session).list(
                ListFilter(include_done=include_done, limit=limit)
            )
        )
        if not tasks:
            typer.echo('No tasks')
            return
        lines = [
            f"{task.id:>3} [{'x' if  task.done else ' '}] {task.title}"
            for task in tasks
        ]
        typer.echo('\n'.join(lines))


@app.command()
@handle_errors
def done(task_id: int = typer.Argument(..., min=1)) -> None:
    with session_scope() as session:
        task = _service(session).complete(task_id)
        typer.echo(f"Done[🗸]: {task.id} - {task.title}")


@app.command()
@handle_errors
def delete(task_id: int = typer.Argument(..., min=1)) -> None:
    with session_scope() as session:
        _service(session).delete(task_id)
        typer.echo(f"Deleted[✕]: {task_id}")
