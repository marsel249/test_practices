import requests
import pytest
from utils.data_generator import DataGenerator
from faker import Faker
from clients.api_manager import ApiManager

faker = Faker()


@pytest.fixture(scope="session")
def session():
    """
    Фикстура для создания HTTP-сессии.
    """
    http_session = requests.Session()
    yield http_session
    http_session.close()


@pytest.fixture(scope="session")
def api_manager(session):
    """
    Фикстура для создания экземпляра ApiManager.
    """
    return ApiManager(session)


@pytest.fixture(scope='function')
def test_user():
    # Генерация случайного пользователя для тестов
    random_email = DataGenerator.generate_random_email()
    random_name = DataGenerator.generate_random_name()
    random_password = DataGenerator.generate_random_password()

    return {
        "email": random_email,
        "fullName": random_name,
        "password": random_password,
        "passwordRepeat": random_password,
        "roles": ["USER"]
    }


@pytest.fixture(scope='function')
def registered_user(api_manager, test_user):
    response = api_manager.auth_api.register_user(test_user).json()
    test_user['id'] = response['id']
    return test_user

@pytest.fixture(scope='function')
def login_registered_user(api_manager, registered_user):
    response = api_manager.auth_api.login_user(registered_user).json()

    return registered_user

