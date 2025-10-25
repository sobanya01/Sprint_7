# пустые поля

REGISTER_TEST_DATA_MISSING_FIELDS = [
    (
        'Отсутствует логин', 
        {"login": '', "password": "GENERATE", "firstName": "GENERATE"}
    ),
    (
        'Пустой логин', 
        {"login": "", "password": "GENERATE", "firstName": "GENERATE"}
    ),
    (
        'Пустой пароль', 
        {"login": "GENERATE", "password": "", "firstName": "GENERATE"}
    ),
]


LOGIN_TEST_DATA_MISSING_FIELDS = [
    (
        'Пустой логин', 
        {"login": "", "password": "GENERATE"}
    ),
    (
        'Пустой пароль', 
        {"login": "GENERATE", "password": ""}
    ),
]

LOGIN_TEST_DATA_MODIFY_FIElDS = [
    (
        'Пустой логин', 
        {"login": "MODIFY", "password": "EXISTS"}
    ),
    (
        'Пустой пароль', 
        {"login": "EXISTS", "password": "MODIFY"}
    ),
]

CREATE_ORDER_DIFFERENT_COLORS_DATA = [
    # (
    #     'Цвет BLACK',
    #     {
    #         "firstName": "Naruto",
    #         "lastName": "Uchiha",
    #         "address": "Konoha, 142 apt.",
    #         "metroStation": 4,
    #         "phone": "+7 800 355 35 35",
    #         "rentTime": 5,
    #         "deliveryDate": "2020-06-06",
    #         "comment": "Saske, come back to Konoha",
    #         "color": [
    #             "BLACK"
    #         ]
    #     }
    # ),
    # (
    #     'Цвет GREY',
    #      {
    #         "firstName": "Naruto",
    #         "lastName": "Uchiha",
    #         "address": "Konoha, 142 apt.",
    #         "metroStation": 4,
    #         "phone": "+7 800 355 35 35",
    #         "rentTime": 5,
    #         "deliveryDate": "2020-06-06",
    #         "comment": "Saske, come back to Konoha",
    #         "color": [
    #             "GREY"
    #         ]
    #     }
    # ),
    (
        'Цвета и BLACK и GREY',
         {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2020-06-06",
            "comment": "Saske, come back to Konoha",
            "color": [
                "BLACK",
                "GREY"
            ]
        }
    ),
    (
        'Без цвета',
         {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2020-06-06",
            "comment": "Saske, come back to Konoha",
            "color": None
        }
    )
]