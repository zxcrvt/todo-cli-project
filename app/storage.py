import json
import os

class Storage:
    def __init__(self, filename="tasks.json"):
        self.filename = filename

    def load_tasks(self):
        """Загружает задачи из файла JSON."""
        if not os.path.exists(self.filename):
            return []
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []

    def save_tasks(self, tasks):
        """Сохраняет задачи в файл JSON."""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(tasks, f, ensure_ascii=False, indent=4)