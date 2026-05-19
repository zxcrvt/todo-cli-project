import unittest
import os
from app.storage import Storage
from app.commands import TodoController
from app.exceptions import TaskNotFoundError

class TestTodoApp(unittest.TestCase):
    def setUp(self):
        # Используем отдельный временный файл для тестов
        self.test_file = "test_tasks.json"
        self.storage = Storage(self.test_file)
        self.controller = TodoController(self.storage)

    def tearDown(self):
        # Удаляем временный файл после каждого теста
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_add_task(self):
        task = self.controller.add_task("Тестовая задача")
        self.assertEqual(task['title'], "Тестовая задача")
        self.assertEqual(task['status'], "TODO")
        self.assertEqual(task['id'], 1)

    def test_list_tasks(self):
        self.controller.add_task("Задача 1")
        self.controller.add_task("Задача 2")
        tasks = self.controller.list_tasks()
        self.assertEqual(len(tasks), 2)

    def test_complete_task(self):
        self.controller.add_task("Купить хлеб")
        updated_task = self.controller.complete_task(1)
        self.assertEqual(updated_task['status'], "DONE")

    def test_complete_non_existent_task(self):
        with self.assertRaises(TaskNotFoundError):
            self.controller.complete_task(999)

if __name__ == '__main__':
    unittest.main()
