# Flask Todo App - REST API Enhancement

## Original Project
- Original Author: patrickloeber
- Original Repository: https://github.com/patrickloeber/flask-todo
- A simple Todo web app using Flask and SQLite

## My Enhancement
I added a full REST API with complete CRUD functionality on top of the original app.

## New API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/todos | Get all todos |
| GET | /api/todos/<id> | Get a single todo |
| POST | /api/todos | Create a new todo |
| PUT | /api/todos/<id> | Update a todo |
| DELETE | /api/todos/<id> | Delete a todo |

## Installation

1. Clone the repository:
   git clone https://github.com/Shamz2614/flask-todo.git
   cd flask-todo

2. Install dependencies:
   pip install flask flask-sqlalchemy flask-restx pytest pytest-cov

3. Run the app:
   python app.py

4. Visit: http://127.0.0.1:5000

## Running Tests
pytest test_api.py -v --cov=api --cov-report=term-missing

## New Files Added
- api.py - REST API routes
- models.py - Database models
- test_api.py - Unit tests (100% coverage)

## HTTP Status Codes Used
- 200 OK - Successful GET, PUT, DELETE
- 201 CREATED - Successful POST
- 400 BAD REQUEST - Missing required fields
- 404 NOT FOUND - Todo does not exist