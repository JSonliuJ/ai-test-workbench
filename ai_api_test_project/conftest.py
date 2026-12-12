import pytest
import time
from common.http_client import HttpClient

BASE_URL="http://localhost:8000/api/v1"
@pytest.fixture(scope="session")
def http_client():
    client = HttpClient(base_url=BASE_URL)
    #yield暂停执行，等待测试代码执行完成
    yield client
    #用例执行完后的操作
    client.session.close()

@pytest.fixture(scope="session")
def login_token(http_client):
    login_resp = http_client.send("post", "/auth/login", json={"username": "admin", "password": "admin123"})
    assert login_resp.status_code == 200
    token = login_resp.json()["access_token"]
    yield token