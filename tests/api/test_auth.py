from models.base_models import LogOutMessage, DoubleLogoutMessage


class TestAuth:
    def test_register_user(self, api_manager, test_user):
        response = api_manager.auth_api.register_user(test_user)
        response_data = response.json()

        # Проверки
        assert response_data["email"] == test_user["email"], "Email не совпадает"
        assert "id" in response_data, "ID пользователя отсутствует в ответе"
        assert "USER" in response_data["roles"], "Роль USER должна быть у пользователя"

    def test_register_and_login_user(self, api_manager, registered_user):
        login_data = {
            "email": registered_user["email"],
            "password": registered_user["password"]
        }
        response = api_manager.auth_api.login_user(login_data)
        response_data = response.json()

        # Проверки
        assert "accessToken" in response_data, "Токен доступа отсутствует в ответе"
        assert response_data["user"]["email"] == registered_user["email"], "Email не совпадает"

    def test_logout_user(self, api_manager, login_registered_user):
        '''Выходим из учетной записи'''
        response = api_manager.auth_api.logout_user()
        response_data = response.json()

        LogOutMessage.model_validate(response_data) #Валидируем структуру ответа
        assert response_data['message'] == 'Вы вышли из учётной записи', 'Собщение о выходе из учетной записи - отсутствует'

    def test_double_logout_user(self, api_manager, login_registered_user):
        '''Дважды Выходим из учетной записи'''
        response = api_manager.auth_api.logout_user() #Выход из учетки
        response = api_manager.auth_api.logout_user(expected_status=401) #Повторный выход из учетки
        response_data = response.json()

        DoubleLogoutMessage.model_validate(response_data) #Валидируем структуру ответа
        assert response_data['message'] == 'Неверный токен', 'Собщение о не верном токене - отсутствует'
        assert response_data['error'] == 'Unauthorized', 'Собщение о отсутствии доступа - отсутствует'