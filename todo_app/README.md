# Todo App 📝

A simple desktop **Todo List application** built with **Python and PyQt5**.

This project allows users to create tasks, assign due dates, mark tasks as completed, delete tasks, and mark important tasks with a star.

## Screenshot

<p align="center">
  <img src="assets/todo.png" alt="todo_app" width="300">
</p>

##  Demo

A short demonstration of the Todo App:

[▶ Watch the Todo App Demo](demo/todo-app-demo.mp4)

##  Features

*  Add new tasks
*  Assign a due date to a task
*  Calendar dialog for selecting dates
*  Mark tasks as completed
* ~~Automatically strike through completed tasks~~
*  Mark tasks as important
*  Delete tasks
*  Automatically organize completed and incomplete tasks
*  Desktop GUI built with PyQt5

##  Project Overview

The application provides a simple interface for managing daily tasks.

When a task is added, it appears in the task list. Tasks can optionally have a due date. Completed tasks are visually marked and moved to the completed section of the task list.

##  Project Structure

```text
todo_app/
│
├── todo_list.py
├── task_widget.py
├── calendar.py
│
├── todo_list.ui
├── task_widget.ui
├── calendar.ui
│
├── icons/
│   ├── icons8-star-48.png
│   └── icons8-star-48 (1).png
│
├── assets/
│   └── todo-app.png
│
└── README.md
```

### `todo_list.py`

The main application window and the main controller of the Todo List.

It handles:

* Adding tasks
* Selecting due dates
* Removing due dates
* Managing the task layout
* Moving completed tasks
* Deleting tasks

### `task_widget.py`

Contains the custom `TaskWidget` used to represent each task.

Each task can:

* Be marked as completed
* Be deleted
* Be marked as important
* Display a due date

The widget uses PyQt5 signals to communicate changes back to the main application.

### `calendar.py`

Contains the custom calendar dialog used to select a task's due date.

It uses `QCalendarWidget` and emits the selected date through a custom PyQt5 signal.

### `.ui` Files

The user interface was designed using **Qt Designer**.

* `todo_list.ui` — Main Todo List interface
* `task_widget.ui` — Individual task interface
* `calendar.ui` — Calendar dialog

### `icons/`

Contains the icons used by the application, including the star icons for marking tasks as important.

##  Technologies

* Python
* PyQt5
* Qt Designer

##  Installation

Install Python and PyQt5:

```bash
pip install PyQt5
```

Clone the repository and navigate to the Todo App directory:

```bash
cd todo-app
```

## ▶ Run the Application

Run:

```bash
python todo_list.py
```

Make sure the `.ui` files and the `icons` folder remain in the same project directory because the application loads them at runtime.

##  Concepts Practiced

This project was created to practice:

* Python Object-Oriented Programming
* PyQt5
* Qt Designer
* Signals and Slots
* Custom PyQt5 Widgets
* `QVBoxLayout`
* `QCalendarWidget`
* `QDialog`
* Dynamic widget creation
* Event handling
* Lists and loops
* Basic GUI application architecture

##  Future Improvements

Possible improvements for future versions:

*  Save tasks between application sessions
*  Add SQLite database support
*  Add task search and filtering
*  Add separate categories
*  Add reminders
*  Add task statistics
*  Improve the user interface
*  Add dark mode

##  Author

Created as a Python and PyQt5 practice project.
