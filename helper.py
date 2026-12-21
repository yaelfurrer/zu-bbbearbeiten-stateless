import csv
import io
from dataclasses import dataclass
from datetime import date

todos = []


@dataclass
class Todo:
    title: str
    date: date
    isCompleted: bool = False


def add(title, todoDate):
    title = title.replace("b", "bbb").replace("B", "Bbb")
    todos.append(Todo(title, date.fromisoformat(todoDate)))
    todos.sort(key=lambda x: x.date)


def get_all():
    return todos


def get(index):
    return todos[index]


def update(index):
    todos[index].isCompleted = not todos[index].isCompleted


def get_csv():
    output = io.StringIO()
    writer = csv.writer(output)
    for todo in todos:
        writer.writerow([todo.title, todo.date, todo.isCompleted])
    return output.getvalue()
