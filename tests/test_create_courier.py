import pytest
from services.courier_service import CourierService
from helpers import *
from data import *
import allure

@allure.suite("Тесты на создание курьера")
class TestCourierCreation: #Тесты для ручки /api/v1/courier.

    # --- Проверка: курьера можно создать, возвращается 201 и {"ok":true} ---
    @allure.title("Успешное создание нового курьера")
    @allure.description("Проверяет, что при создании курьера с уникальными данными возвращается статус 201 Created и тело ответа {\"ok\":true}.")
    def test_create_courier_success(self): 
        svc = CourierService()

        with allure.step("Генерация уникальных данных для курьера (login, password, firstName)"):
            login = generate_random_string(11)
            password = generate_random_string(11)
            first_name = generate_random_string(11)
        
        with allure.step(f"Отправка POST запроса на /api/v1/courier с логином '{login}'"):
            response = svc.create_courier(login, password, first_name)
        r_json = response.json()

        with allure.step("Проверка статус-кода и тела ответа"):
            assert response.status_code == 201, f"Ожидался 201, получен {response.status_code}"
            assert r_json.get("ok") == True

        with allure.step("Удаление созданного курьера для очистки тестовых данных"):
            id = svc.login_courier(login, password).json()["id"] 
            svc.delete_courier(id) 


    # --- Проверка: нельзя создать двух одинаковых курьеров(409 Conflict) ---
    @allure.title("Ошибка 409: Попытка создать курьера с уже существующим логином")
    @allure.description("Проверяет, что повторная попытка создания курьера с тем же логином, паролем и именем возвращает статус 409 Conflict и соответствующее сообщение об ошибке.")
    def test_create_duplicate_courier_returns_error(self): 
        svc = CourierService()

        with allure.step("Генерация и первое успешное создание курьера"):
            login = generate_random_string(11)
            password = generate_random_string(11)
            first_name = generate_random_string(11)
            svc.create_courier(login, password, first_name) # создаю курьера 
            
        with allure.step(f"Повторная отправка POST запроса на /api/v1/courier с уже использованным логином '{login}'"):
            response = svc.create_courier(login, password, first_name) # создаю курьера с теми же данными еще раз
        r_json = response.json() 
        
        with allure.step("Проверка статус-кода и сообщения об ошибке"):
            assert response.status_code == 409, f"Ожидался 409, получен {response.status_code}"
            assert r_json.get("message") == "Этот логин уже используется. Попробуйте другой.", f"Неверное сообщение об ошибке: {r_json.get('message')}"

        with allure.step("Удаление созданного курьера для очистки тестовых данных"):
            id = svc.login_courier(login, password).json()["id"] 
            svc.delete_courier(id) 


    # --- Проверка: нельзя создать курьера при отсутствии обязательного поля (логин, пароль) (код 400) ---
    @allure.title("Ошибка 400: Отсутствие обязательного поля при создании курьера: {case_id}")
    @allure.description("Параметризованный тест. Проверяет, что отсутствие либо 'login', либо 'password' в запросе на создание курьера приводит к статусу 400 Bad Request и соответствующему сообщению.")
    @pytest.mark.parametrize('case_id, payload_template', REGISTER_TEST_DATA_MISSING_FIELDS)
    def test_create_courier_missing_required_fields_returns_error(self, case_id, payload_template):
        svc = CourierService()
        
        with allure.step(f"Формируем данные для запроса (отсутствует поле: {case_id})"):
            payload = process_courier_payload(payload_template)
        
        with allure.step("Отправка POST запроса на /api/v1/courier"):
            response = svc.create_courier(payload['login'], payload['password'], payload['firstName']) 
        r_json = response.json()
        
        with allure.step("Проверка статус-кода и сообщения об ошибке"):
            assert response.status_code == 400, f"Ожидался 400, получен {response.status_code} для кейса: {case_id}"
            assert r_json.get("message") == "Недостаточно данных для создания учетной записи", f"Неверное сообщение для кейса: {case_id}"


    # --- Проверка: Ошибка при использовании существующего логина (код 409) ---
    @allure.title("Ошибка 409: Попытка создать курьера с логином, который уже используется")
    @allure.description("Проверяет, что создание нового курьера с существующим 'login' (но другим 'password' и 'firstName') возвращает статус 409 Conflict.")
    def test_create_courier_with_existing_login_returns_error(self): 
        svc = CourierService()

        with allure.step("Генерация данных для первого курьера и его успешное создание"):
            login = generate_random_string(11)
            password_original = generate_random_string(11)
            first_name_original = generate_random_string(11)
            svc.create_courier(login, password_original, first_name_original) 
        
        with allure.step("Генерация уникальных данных для второго курьера (только password и firstName)"):
            password_duplicate = generate_random_string(11)
            first_name_duplicate = generate_random_string(11)

        with allure.step(f"Повторная отправка POST запроса с прежним логином '{login}' и новыми данными"):
            response = svc.create_courier(login, password_duplicate, first_name_duplicate)
        r_json = response.json() 
        
        with allure.step("Проверка статус-кода и сообщения об ошибке"):
            assert response.status_code == 409, f"Ожидался 409, получен {response.status_code}"
            assert r_json.get("message") == "Этот логин уже используется. Попробуйте другой.", f"Неверное сообщение об ошибке: {r_json.get('message')}"

        with allure.step("Удаление первого курьера для очистки тестовых данных"):
            id = svc.login_courier(login, password_original).json()["id"] 
            svc.delete_courier(id)