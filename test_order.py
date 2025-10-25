import pytest
from services.order_service import OrderService
from data import CREATE_ORDER_DIFFERENT_COLORS_DATA
import allure # Добавляем импорт allure


@allure.suite("Тесты на Заказы")
class TestOrder: # Тесты для ручек /api/v1/orders (Создание и Список).
    
    @pytest.mark.parametrize('case_id, test_data', CREATE_ORDER_DIFFERENT_COLORS_DATA)
    @allure.title("Успешное создание заказа с различными комбинациями цветов: {case_id}")
    @allure.description("Параметризованный тест. Проверяет успешное создание заказа (статус 201) при передаче различных комбинаций полей 'color' (BLACK, GREY, оба, ни одного) и наличие номера трека в ответе.")
    def test_order_create_various_colors_success(self, case_id, test_data):
        svc = OrderService()

        with allure.step(f"Отправка запроса на создание заказа с комбинацией цветов: {test_data.get('color', '[]')}"):
            response = svc.create_order(test_data)
        
        with allure.step("Проверка статус-кода 201"):
            assert response.status_code == 201, f"Ожидался 201, получен {response.status_code} для кейса: {case_id}"
        
        with allure.step("Проверка наличия номера трека в теле ответа"):
            track_no = response.json()["track"]
            assert track_no is not None, f"Ожидалось поле track в теле ответа"
        
        with allure.step(f"Отмена созданного заказа с треком: {track_no}"):
            svc.cancel_order(track_no)


    @allure.title("Получение списка заказов: статус 200 и непустой список")
    @allure.description("Проверяет, что запрос на получение списка заказов возвращает статус 200 OK и непустой список в теле ответа.")
    def test_get_order_list_returns_data(self): 
        svc = OrderService()

        with allure.step("Отправка GET запроса на получение списка заказов"):
            response = svc.orders_list()
            
        with allure.step("Проверка статус-кода 200"):
            assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"
            
        with allure.step("Проверка, что тело ответа содержит непустой список"):
            assert len(response.content) > 0, f"Ожидался непустой список заказов, получен: {response.json()}"
            