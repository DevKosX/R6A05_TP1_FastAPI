import json
import pytest

from app.factories.users_factory import UsersFactory


def test_should_return_users_given_json_with_users_key(tmp_path):
    # Arrange
    payload = {
        "users": [
            {"id": 1, "login": "alice", "age": 22},
            {"id": 2, "login": "bob", "age": 25},
        ]
    }
    p = tmp_path / "users.json"
    p.write_text(json.dumps(payload), encoding="utf-8")

    factory = UsersFactory()

    # Act
    users = factory.create_users(str(p))

    # Assert (1 assertion métier)
    assert len(users) == 2


def test_should_raise_value_error_given_json_without_users_key(tmp_path):
    # Arrange
    payload = {"items": []}
    p = tmp_path / "users.json"
    p.write_text(json.dumps(payload), encoding="utf-8")

    factory = UsersFactory()

    # Act / Assert
    with pytest.raises(ValueError, match="No users found"):
        factory.create_users(str(p))

# mes tests aaa

def test_should_return_empty_list_given_json_with_empty_users(tmp_path):
    payload = {"users": []}
    p = tmp_path / "users.json"
    p.write_text(json.dumps(payload), encoding="utf-8")
    factory = UsersFactory()
    users = factory.create_users(str(p))
    assert users == []


def test_should_return_users_with_correct_attributes(tmp_path):
    payload = {
        "users": [
            {"id": 10, "login": "charlie", "age": 30}
        ]
    }
    p = tmp_path / "users.json"
    p.write_text(json.dumps(payload), encoding="utf-8")
    factory = UsersFactory()
    users = factory.create_users(str(p))
    assert users[0].login == "charlie"


def test_should_raise_file_not_found_error_given_non_existing_file():
    factory = UsersFactory()
    with pytest.raises(FileNotFoundError):
        factory.create_users("file_that_does_not_exist.json")


def test_should_raise_json_decode_error_given_invalid_json(tmp_path):
    # Arrange
    p = tmp_path / "users.json"
    p.write_text("invalid json content", encoding="utf-8")
    factory = UsersFactory()

    # Act / Assert
    with pytest.raises(json.JSONDecodeError):
        factory.create_users(str(p))

def test_should_create_users_with_correct_ids(tmp_path):
    # Arrange
    payload = {
        "users": [
            {"id": 5, "login": "david", "age": 40}
        ]
    }
    p = tmp_path / "users.json"
    p.write_text(json.dumps(payload), encoding="utf-8")
    factory = UsersFactory()
    users = factory.create_users(str(p))
    assert users[0].id == 5


def test_should_create_users_with_correct_age(tmp_path):
    payload = {
        "users": [
            {"id": 7, "login": "emma", "age": 18}
        ]
    }
    p = tmp_path / "users.json"
    p.write_text(json.dumps(payload), encoding="utf-8")
    factory = UsersFactory()
    users = factory.create_users(str(p))
    assert users[0].age == 18


