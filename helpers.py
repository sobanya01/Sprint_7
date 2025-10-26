import random
import string


# генератор строк
def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = "".join(random.choice(letters) for i in range(length))
    return random_string


def remove_last_symbol_from_string(str):
    return str[:-1]
