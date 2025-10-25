from services.courier_service import CourierService
from data import LOGIN_TEST_DATA_MISSING_FIELDS, LOGIN_TEST_DATA_MODIFY_FIElDS
from helpers import generate_random_string, process_courier_payload_with_existing_params
import pytest
import allure
import pytest

@allure.suite("Авторизация курьера")
class TestCourierLogin:  # Тесты для ручки /api/v1/courier/login.
    
    @allure.title("Успешная авторизация курьера: статус 200 и возврат id")
    @allure.description("Проверяет, что существующий курьер может авторизоваться, получая статус 200 OK и непустой 'id' в ответе.")
    def test_login_courier_success(self, create_and_delete_courier):  # Проверка: курьер может авторизоваться (200), возвращается id.
        login = create_and_delete_courier[0]
        password = create_and_delete_courier[1]

        svc = CourierService()
        
        with allure.step(f"Авторизация курьера с логином '{login}' и паролем '{password}'"):
            response = svc.login_courier(login, password)
            
        with allure.step("Проверка статус-кода"):
            assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"
            
        with allure.step("Проверка наличия id в теле ответа"):
            assert response.json()["id"] is not None, "Поле 'id' отсутствует или равно None в теле ответа"


    @pytest.mark.parametrize('case_id, test_data', LOGIN_TEST_DATA_MISSING_FIELDS)
    @allure.title("Ошибка 400: отсутствует обязательное поле (логин или пароль) при авторизации")
    @allure.description("Проверяет, что запрос авторизации без одного из обязательных полей (логин или пароль) возвращает статус 400 Bad Request.")
    def test_login_courier_missing_required_field_returns_error(self, case_id, test_data):  # Проверка: если какого-то поля нет, запрос возвращает 400.
        # Принимает данные, где отсутствует либо login, либо password. (Параметризованный)
        svc = CourierService()
        
        missing_field = 'login' if test_data.get('login') is None else 'password'
        
        with allure.step(f"Попытка авторизации с отсутствующим полем: {missing_field} (Кейс: {case_id})"):
            response = svc.login_courier(test_data.get('login'), test_data.get('password'))
            
        with allure.step("Проверка статус-кода"):
            assert response.status_code == 400, f"Ожидался 400, получен {response.status_code} для кейса: {case_id}"


    @allure.title("Ошибка 404: авторизация под несуществующим пользователем")
    @allure.description("Проверяет, что попытка авторизации с рандомными, несуществующими логином и паролем возвращает статус 404 Not Found.")
    def test_login_nonexistent_user_returns_error(self):  # Проверка: авторизация под несуществующим пользователем (404).
        login = generate_random_string(11)
        password = generate_random_string(11)

        svc = CourierService()

        with allure.step(f"Попытка авторизации с несуществующим логином '{login}' и паролем '{password}'"):
            response = svc.login_courier(login, password)
            
        with allure.step("Проверка статус-кода"):
            assert response.status_code == 404, f"Ожидался 404, получен {response.status_code}"


    @pytest.mark.parametrize('case_id, test_data', LOGIN_TEST_DATA_MODIFY_FIElDS)
    @allure.title("Ошибка 404: авторизация с неверными учетными данными")
    @allure.description("Проверяет, что при попытке авторизации с неправильным логином и/или паролем (измененным на 1 символ) возвращается статус 404 Not Found.")
    def test_courier_login_incorrect_credentials_returns_error(self, create_and_delete_courier, case_id, test_data):  # Проверка: Ошибка при неправильном логине/пароле (код 404).
        # Принимает данные, где либо login, либо password (или оба) неправильные (например, измененный на 1 символ).(параметризованный)
        login = create_and_delete_courier[0]
        password = create_and_delete_courier[1]
        
        payload_dict = process_courier_payload_with_existing_params(test_data, login, password)

        svc = CourierService()
        
        with allure.step(f"Попытка авторизации с неверными данными (Кейс: {case_id}). Использованы логин '{payload_dict['login']}' и пароль '{payload_dict['password']}'"):
            response = svc.login_courier(payload_dict['login'], payload_dict['password'])
            
        with allure.step("Проверка статус-кода"):
            assert response.status_code == 404, f"Ожидался 404, получен {response.status_code} для кейса: {case_id}"