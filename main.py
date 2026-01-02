import json
import os
from dataclasses import dataclass, asdict
from typing import List, Optional

DATA_FILE = "todos.json"


@dataclass
class Todo:
	id: int
	title: str
	description: str = ""
	completed: bool = False


def load_todos() -> List[Todo]:
	if not os.path.exists(DATA_FILE):
		return []
	try:
		with open(DATA_FILE, "r", encoding="utf-8") as f:
			data = json.load(f)
			return [Todo(**item) for item in data]
	except Exception:
		return []


def save_todos(todos: List[Todo]):
	with open(DATA_FILE, "w", encoding="utf-8") as f:
		json.dump([asdict(t) for t in todos], f, indent=2, ensure_ascii=False)


def next_id(todos: List[Todo]) -> int:
	if not todos:
		return 1
	return max(t.id for t in todos) + 1


def add_todo(todos: List[Todo]):
	title = input("Title: ").strip()
	if not title:
		print("Title cannot be empty.")
		return
	desc = input("Description (optional): ").strip()
	t = Todo(id=next_id(todos), title=title, description=desc)
	todos.append(t)
	save_todos(todos)
	print(f"Added todo #{t.id}.")


def view_todos(todos: List[Todo]):
	if not todos:
		print("No todos yet.")
		return
	print("\nTodos:")
	for t in todos:
		status = "✔" if t.completed else " "
		print(f"[{status}] {t.id}: {t.title} - {t.description}")
	print("")


def find_todo(todos: List[Todo], tid: int) -> Optional[Todo]:
	for t in todos:
		if t.id == tid:
			return t
	return None


def update_todo(todos: List[Todo]):
	try:
		tid = int(input("Enter todo id to update: "))
	except ValueError:
		print("Invalid id.")
		return
	t = find_todo(todos, tid)
	if not t:
		print("Todo not found.")
		return
	new_title = input(f"New title (leave blank to keep '{t.title}'): ").strip()
	new_desc = input(f"New description (leave blank to keep current): ").strip()
	if new_title:
		t.title = new_title
	if new_desc:
		t.description = new_desc
	save_todos(todos)
	print(f"Updated todo #{t.id}.")


def delete_todo(todos: List[Todo]):
	try:
		tid = int(input("Enter todo id to delete: "))
	except ValueError:
		print("Invalid id.")
		return
	t = find_todo(todos, tid)
	if not t:
		print("Todo not found.")
		return
	todos.remove(t)
	save_todos(todos)
	print(f"Deleted todo #{tid}.")


def toggle_todo(todos: List[Todo]):
	try:
		tid = int(input("Enter todo id to toggle complete: "))
	except ValueError:
		print("Invalid id.")
		return
	t = find_todo(todos, tid)
	if not t:
		print("Todo not found.")
		return
	t.completed = not t.completed
	save_todos(todos)
	state = "completed" if t.completed else "not completed"
	print(f"Todo #{t.id} marked {state}.")


def print_menu():
	print("\nTodo App")
	print("1) Add todo")
	print("2) View todos")
	print("3) Update todo")
	print("4) Delete todo")
	print("5) Toggle complete")
	print("6) Quit")


def main():
	todos = load_todos()
	while True:
		print_menu()
		choice = input("Choose an option: ").strip()
		if choice == "1":
			add_todo(todos)
		elif choice == "2":
			view_todos(todos)
		elif choice == "3":
			update_todo(todos)
		elif choice == "4":
			delete_todo(todos)
		elif choice == "5":
			toggle_todo(todos)
		elif choice == "6":
			print("Goodbye!")
			break
		else:
			print("Invalid choice.")


if __name__ == "__main__":
	main()
