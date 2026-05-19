class TodoError(Exception):
    """Базовое исключение для нашего CLI-приложения."""
    pass

class TaskNotFoundError(TodoError):
    """Исключение, если задача с указанным ID не найдена."""
    def __init__(self, task_id):
        super().__init__(f"Ошибка: Задача с ID {task_id} не найдена.")