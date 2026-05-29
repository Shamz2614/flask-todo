import pytest
from app import app
from models import db, Todo


@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.app_context():
        db.create_all()
        yield app.test_client()
        db.drop_all()


# ✅ POSITIVE TESTS

def test_get_todos_empty(client):
    res = client.get('/api/todos')
    assert res.status_code == 200
    assert res.get_json() == []

def test_create_todo(client):
    res = client.post('/api/todos', json={'title': 'Test todo'})
    assert res.status_code == 201
    assert res.get_json()['title'] == 'Test todo'
    assert res.get_json()['complete'] == False

def test_get_single_todo(client):
    client.post('/api/todos', json={'title': 'Test todo'})
    res = client.get('/api/todos/1')
    assert res.status_code == 200
    assert res.get_json()['id'] == 1

def test_update_todo(client):
    client.post('/api/todos', json={'title': 'Test todo'})
    res = client.put('/api/todos/1', json={'title': 'Updated', 'complete': True})
    assert res.status_code == 200
    assert res.get_json()['title'] == 'Updated'
    assert res.get_json()['complete'] == True

def test_delete_todo(client):
    client.post('/api/todos', json={'title': 'Test todo'})
    res = client.delete('/api/todos/1')
    assert res.status_code == 200
    assert res.get_json()['message'] == 'Todo deleted successfully'

def test_get_todos_after_create(client):
    client.post('/api/todos', json={'title': 'Test todo'})
    res = client.get('/api/todos')
    assert res.status_code == 200
    assert len(res.get_json()) == 1


# ❌ NEGATIVE TESTS

def test_get_nonexistent_todo(client):
    res = client.get('/api/todos/999')
    assert res.status_code == 404
    assert res.get_json()['error'] == 'Todo not found'

def test_create_todo_no_title(client):
    res = client.post('/api/todos', json={})
    assert res.status_code == 400
    assert res.get_json()['error'] == 'Title is required'

def test_update_nonexistent_todo(client):
    res = client.put('/api/todos/999', json={'title': 'Ghost'})
    assert res.status_code == 404
    assert res.get_json()['error'] == 'Todo not found'

def test_delete_nonexistent_todo(client):
    res = client.delete('/api/todos/999')
    assert res.status_code == 404
    assert res.get_json()['error'] == 'Todo not found'