class ToDoError(Exception):
    """Базовая ошибка приложения"""

class TaskNotFound(ToDoError):
    """Задача не найдена"""

class StorageError(ToDoError):
    """Ошибка работы с хранилищем"""

    