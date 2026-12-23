"""Tests for the task API.

Run with:  pytest

Notice the pattern: create a fresh database for the test run, register a user,
log in, then use that token for every request. Copy this structure for your
own tests.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db.session import Base, get_db
from app.main import app

TEST_DB = "sqlite:///./test.db"
engine = create_engine(TEST_DB, connect_args={"check_same_thread": False})
TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def fresh_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def token(client):
    client.post(
        "/api/auth/register",
        json={"email": "test@cloudus.com", "password": "password123"},
    )
    res = client.post(
        "/api/auth/login",
        data={"username": "test@cloudus.com", "password": "password123"},
    )
    return res.json()["access_token"]


@pytest.fixture
def auth_headers(token):
    return {"Authorization": f"Bearer {token}"}


def test_health(client):
    assert client.get("/health").status_code == 200


def test_register_returns_no_password(client):
    res = client.post(
        "/api/auth/register",
        json={"email": "a@b.com", "password": "password123"},
    )
    assert res.status_code == 201
    assert "hashed_password" not in res.json()
    assert "password" not in res.json()


def test_duplicate_email_rejected(client):
    payload = {"email": "a@b.com", "password": "password123"}
    client.post("/api/auth/register", json=payload)
    res = client.post("/api/auth/register", json=payload)
    assert res.status_code == 400


def test_tasks_require_auth(client):
    assert client.get("/api/tasks").status_code == 401


def test_create_and_list_task(client, auth_headers):
    res = client.post(
        "/api/tasks",
        json={"title": "Write tests", "priority": "high"},
        headers=auth_headers,
    )
    assert res.status_code == 201
    assert res.json()["title"] == "Write tests"
    assert res.json()["done"] is False

    listed = client.get("/api/tasks", headers=auth_headers)
    assert listed.status_code == 200
    assert len(listed.json()) == 1


def test_invalid_priority_rejected(client, auth_headers):
    res = client.post(
        "/api/tasks",
        json={"title": "Bad", "priority": "urgent"},
        headers=auth_headers,
    )
    assert res.status_code == 422


def test_update_task(client, auth_headers):
    created = client.post(
        "/api/tasks", json={"title": "Deploy"}, headers=auth_headers
    ).json()
    res = client.patch(
        f"/api/tasks/{created['id']}", json={"done": True}, headers=auth_headers
    )
    assert res.status_code == 200
    assert res.json()["done"] is True


def test_delete_task(client, auth_headers):
    created = client.post(
        "/api/tasks", json={"title": "Temp"}, headers=auth_headers
    ).json()
    assert client.delete(
        f"/api/tasks/{created['id']}", headers=auth_headers
    ).status_code == 204
    assert client.get(
        f"/api/tasks/{created['id']}", headers=auth_headers
    ).status_code == 404


def test_user_cannot_see_another_users_tasks(client, auth_headers):
    client.post("/api/tasks", json={"title": "Mine"}, headers=auth_headers)

    client.post(
        "/api/auth/register",
        json={"email": "other@cloudus.com", "password": "password123"},
    )
    other = client.post(
        "/api/auth/login",
        data={"username": "other@cloudus.com", "password": "password123"},
    ).json()["access_token"]

    res = client.get("/api/tasks", headers={"Authorization": f"Bearer {other}"})
    assert res.status_code == 200
    assert res.json() == []
