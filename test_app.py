import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_page(client):
    """Prueba que la página de inicio carga bien (código 200)"""
    rv = client.get('/')
    assert rv.status_code == 200

def test_suma_correcta(client):
    """Prueba que 5 + 5 sea 10"""
    rv = client.post('/sumar', data=dict(num1=5, num2=5))
    assert b'10' in rv.data