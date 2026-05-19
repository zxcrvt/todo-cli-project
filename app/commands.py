from app.exceptions import TaskNotFoundError


class TodoController:
    def __init__(self, storage):
        self.storage = storage

    def add_task(self, title):
        """Добавляет новую задачу."""
        tasks = self.storage.load_tasks()
        new_id = max([t['id'] for t in tasks], default=0) + 1

        new_task = {
            "id": new_id,
            "title": title,
            "status": "TODO"
        }
        tasks.append(new_task)
        self.storage.save_tasks(tasks)
        return new_task

    def list_tasks(self):
        """Возвращает список всех задач."""
        return self.storage.load_tasks()

    def complete_task(self, task_id):
        """Отмечает задачу как выполненную."""
        tasks = self.storage.load_tasks()
        for task in tasks:
            if task['id'] == task_id:
                task['status'] = 'DONE'
                self.storage.save_tasks(tasks)
                return task
        raise TaskNotFoundError(task_id)