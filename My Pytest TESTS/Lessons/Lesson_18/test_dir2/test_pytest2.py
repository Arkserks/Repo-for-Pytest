import requests


def test_create_driver(auth_portal):  # Создание водителя
    body = {
        "phone": "+79689999999",
        "surname": "Иванов",
        "name": "Иван",
        "patronymic": "Иванович",
        "passport":
            {
                "passportSeries": "4626",
                "passportNumber": "192857",
                "passportDate": "2023-11-08T12:03:46.510Z",
                "passportIssued": "ОВД город Серпухов"
            }
        ,
        "profile":
            {
                "birthDate": "2023-11-08T12:03:46.510Z",
                "birthPlace": "г. Москва",
                "citizenship": "Россия",
                "email": "example@mail.ru",
                "registrationAddress": "МО г. Серпухов, ул. Ленина д.9 кв. 12"
            }
        ,
        "driverLicense":
            {
                "driversLicenseSeries": "5080",
                "driversLicenseNumber": "785390",
                "driversLicenseDate": "2023-11-08T12:03:46.510Z",
                "driversLicenseIssued": "ГУ МВД Г. Москва №1"
            }

    }
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {auth_portal}'
    }
    response = requests.post(
        'https://apidev.solber.ru/api/drivers/',
        json=body,
        headers=headers
    )
    assert response.status_code == 201, response.json()