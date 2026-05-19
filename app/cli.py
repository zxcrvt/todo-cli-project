import sys
from app.commands import TodoController
from app.storage import Storage
from app.exceptions import TodoError


def run():
    storage = Storage()
    controller = TodoController(storage)

    args = sys.argv[1:]

    if not args:
        print("Использование:\n"
              "  python main.py add \"Текст задачи\"  - Добавить задачу\n"
              "  python main.py list                - Показать все задачи\n"
              "  python main.py done <ID>           - Отметить выполненной")
        return

    command = args[0].lower()

    try:
        if command == "add":
            if len(args) < 2:
                print("Ошибка: Укажите название задачи.")
                return
            task = controller.add_task(args[1])
            print(f"Успешно добавлено: [{task['id']}] {task['title']}")

        elif command == "list":
            tasks = controller.list_tasks()
            if not tasks:
                print("Список задач пуст.")
                return
            for task in tasks:
                status_icon = "[✓]" if task['status'] == "DONE" else "[ ]"
                print(f"{task['id']}. {status_icon} {task['title']}")

        elif command == "done":
            if len(args) < 2:
                print("Ошибка: Укажите ID задачи.")
                return
            task_id = int(args[1])
            task = controller.complete_task(task_id)
            print(f"Задача [{task['id']}] отмечена как выполненная!")

        else:
            print(f"Неизвестная команда: {command}")

    except ValueError:
        print("Ошибка: ID задачи должен быть числом.")
    except TodoError as e:
        print(e)
