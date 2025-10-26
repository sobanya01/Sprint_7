# пустые поля

REGISTER_TEST_DATA_MISSING_FIELDS = [
    ("Отсутствует логин", {"login": "", "password": "test-password", "firstName": "test-firstName"}),
    ("Пустой логин", {"login": "", "password": "test-password", "firstName": "test-firstName"}),
    ("Пустой пароль", {"login": "test-login", "password": "", "firstName": "test-firstName"}),
]


LOGIN_TEST_DATA_MISSING_FIELDS = [
    ("Пустой логин", {"login": "", "password": "test-password"}),
    ("Пустой пароль", {"login": "test-login", "password": ""}),
]

CREATE_ORDER_DIFFERENT_COLORS_DATA = [
    (
        "Цвета и BLACK и GREY",
        {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2020-06-06",
            "comment": "Saske, come back to Konoha",
            "color": ["BLACK", "GREY"],
        },
    ),
    (
        "Без цвета",
        {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2020-06-06",
            "comment": "Saske, come back to Konoha",
            "color": None,
        },
    ),
]
