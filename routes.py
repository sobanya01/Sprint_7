# Базовый URL
BASE_URL = 'https://qa-scooter.praktikum-services.ru'

class Courier:
    LOGIN_COURIER_URL = f"{BASE_URL}/api/v1/courier/login"
    CREATE_COURIER_URL = f"{BASE_URL}/api/v1/courier"
    DELETE_COURIER_BASE_URL = f"{BASE_URL}/api/v1/courier" 

class Order:
    ORDER_URL = f"{BASE_URL}/api/v1/orders"
    CANCEL_ORDEER_URL = f"{BASE_URL}/api/v1/orders/cancel/"