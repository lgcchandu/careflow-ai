from fastapi.testclient import TestClient
from main import app
import pytest
@pytest.fixture
def client(tmp_path,monkeypatch):
    monkeypatch.delenv('DATABASE_URL',raising=False)
    monkeypatch.delenv('OPENAI_API_KEY',raising=False)
    monkeypatch.setenv('SQLITE_PATH',str(tmp_path/'test.db'))
    return TestClient(app)
def test_workflow(client):
    assert client.post('/seed').status_code==200
    assert client.post('/seed').status_code==200
    assert client.get('/analytics').json()['total']==30
    assert client.patch('/appointments/DEMO-3',json={'status':'Completed'}).status_code==200
    assert client.get('/analytics').json()['Completed']==21
    assert client.get('/summary').json()['human_review_required']
def test_validation(client):
    a={'id':'DEMO-99','department':'Cardiology','visit_date':'2026-11-27'}
    assert client.post('/appointments',json=a).status_code==201
    assert client.post('/appointments',json=a).status_code==409
    assert client.post('/appointments',json={**a,'id':'real patient'}).status_code==422
    assert client.patch('/appointments/DEMO-0',json={'status':'Pending'}).status_code==404
