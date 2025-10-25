import requests
import random
import string
from routes import Courier
from helpers import generate_random_string

class CourierService:
    def register_new_courier_and_return_login_password(self):
        # создаём список, чтобы метод мог его вернуть
        login_pass = []

        # генерируем логин, пароль и имя курьера
        login = generate_random_string(11)
        password = generate_random_string(11)
        first_name = generate_random_string(11)

        # собираем тело запроса
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }

        # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
        response = requests.post(Courier.CREATE_COURIER_URL, data=payload)

        # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
        if response.status_code == 201:
            login_pass.append(login)
            login_pass.append(password)
            login_pass.append(first_name)

        # возвращаем список
        return login_pass


    def create_courier(self, login, password, first_name):
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }

        return requests.post(Courier.CREATE_COURIER_URL, data=payload)

    def login_courier(self, login, password):
        payload = {
            "login": login,
            "password": password
        }

        return requests.post(Courier.LOGIN_COURIER_URL, data=payload) 
    
    # r_json = response.json()
    # r_json["id"]


    def delete_courier(self, id):
        route = f"{Courier.DELETE_COURIER_BASE_URL}/{id}"

        return requests.delete(route) 
        