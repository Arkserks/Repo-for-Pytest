import dotenv
import requests
import  pytest
from faker.generator import random

import config

dotenv.load_dotenv()

@pytest.mark.xdist_group("auth")
@pytest.fixture(scope="session")
def auth_portal():
    def send_sms(): # Отправка СМС-кода (auth_identificate)
        body = {
            "phone": config.PHONE
        }
        headers = {'Content-Type': 'application/json'}
        response = requests.post(
            'https://apidev.solber.ru/api/auth/identificate',
            json=body,
            headers=headers
        )
        assert response.status_code == 204, response.json()

    def get_auth_token(): # Получение токена (auth_login_v2)
        body = {
            "phone": config.PHONE,
            "code": int(config.SMS_CODE)
        }
        headers = {'Content-Type': 'application/json'}
        response = requests.post(
            'https://apidev.solber.ru/api/auth/login/v2',
            json=body,
            headers=headers
        )
        assert response.status_code == 200, response.json()
        auth_token = response.json().get('response', {}).get('token')
        return auth_token

        # Вызов функций и возврат токена
    send_sms()
    token = get_auth_token()
    return token