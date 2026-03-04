# FastAPI Task Management System

A simple REST API built using **FastAPI** for managing tasks.
The application allows users to create, update, view, and delete tasks while storing data in a **text file using JSON Lines format**.

---

## Features

* Create new tasks
* Retrieve all tasks
* Retrieve a task by ID
* Update existing tasks
* Delete a specific task
* Delete all tasks
* Filter tasks by completion status
* View task statistics

---

## Project Structure

```
fastapi-tasks
│
├── main.py           # FastAPI application and API endpoints
├── models.py         # Pydantic models for data validation
├── helpers.py        # Helper functions for file operations
├── tasks.txt         # File used for task storage
├── requirements.txt  # Python dependencies
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository

```
git clone https://github.com/rita0002/Final-project-FastApi-Task.git
cd Final-project-FastApi-Task
```

Create a virtual environment

```
python -m venv venv
```

Activate the virtual environment

Windows:

```
venv\Scripts\activate
```

Install dependencies

```
pip install -r requirements.txt
```

---

## Running the Application

Start the FastAPI server using Uvicorn:

```
uvicorn main:app --reload
```

The API will run at:

```
http://127.0.0.1:8000
```

Interactive API documentation (Swagger UI):

```
http://127.0.0.1:8000/docs
```

---

## Example Task Format

Tasks are stored in **tasks.txt** using JSON Lines format:

```
{"id":1,"title":"Learn FastAPI","description":"Watch tutorial","completed":false}
{"id":2,"title":"Buy groceries","description":"Milk","completed":true}
```

Each line represents a single task.

