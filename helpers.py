import random
import string

#генератор строк
def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

# генерирует уникальные строки для 'GENERATE'
def get_field_value(value):
    if value == "GENERATE":
        return generate_random_string(11)
    return value

# удаляет ключи со значением None, оставляет пустые строки ('') и возвращает payload
def process_courier_payload(template):
    payload = dict(
        (key, value)
        for key, template_value in template.items()
        if (value := get_field_value(template_value)) is not None
    )
    
    return payload

def process_courier_payload_with_existing_params(template, login, password):
    payload = {}

    for k, v in template.items():
        if "EXISTS" in v:
            if k == "login":
                payload[k] = login
            else:
                payload[k] = password
        if "MODIFY" in v:
            if k == "login":
                payload[k] = remove_last_symbol_from_string(login)
            else:
                payload[k] = remove_last_symbol_from_string(password)
    
    return payload

def remove_last_symbol_from_string(str):
    return str[:-1]