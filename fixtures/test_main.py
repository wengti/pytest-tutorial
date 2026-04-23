import pytest

from fixtures.main import UserManager


@pytest.fixture
def user_manager():
    """Create a fresh instance"""
    return UserManager()


def test_create_new_user(user_manager):
    username = "John Doe"
    email = "john@email.com"
    assert (
        user_manager.add_user(username=username, email=email) == True
    ), "Adding a new user should return True."
    assert (
        user_manager.get_user(username=username) == email
    ), "get_user() should return the user's email."


def test_invalid_user(user_manager):
    username = "John Doe"
    assert (
        user_manager.get_user(username=username) == None
    ), "Accessing a non-existent user should return None"


def test_duplicate_user(user_manager):
    username = "John Doe"
    email = "john@email.com"
    user_manager.add_user(username=username, email=email)
    with pytest.raises(ValueError, match="This user already existed."):
        user_manager.add_user(username=username, email=email)
