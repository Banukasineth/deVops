from app import app

def test_home():
    client = app.test,client()
    response = client.get('/')
    assert response.status_code == 200
    assert b"Hello, Devops World!" in response.data