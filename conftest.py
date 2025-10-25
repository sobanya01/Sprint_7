import pytest
from services.courier_service import CourierService

@pytest.fixture()
def create_and_delete_courier():
    courier = CourierService()
    creds_list = courier.register_new_courier_and_return_login_password()

    login = creds_list[0]
    password = creds_list[1]
    # first_name = creds_list[2]


    yield creds_list
    
    id = courier.login_courier(login, password)

    if courier.login_courier(login, password).status_code == 200:
        courier.delete_courier(id)
