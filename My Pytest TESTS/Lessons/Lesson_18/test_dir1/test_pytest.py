import requests
import pytest
import allure


@pytest.mark.smoke
@allure.feature("Управление водителями")
@allure.story("Получение списка водителей")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("endpoint, expected_status", [
    ("/api/drivers/list", 200),  # Корректный запрос на получение списка водителей
    ("/api/drivers/invalid", 400)  # Некорректный запрос
])
def test_drivers_list(auth_portal, endpoint, expected_status):
    """Тест на получение списка водителей и проверку ответа на валидность"""

    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {auth_portal}'
    }

    with allure.step("Отправка GET запроса к эндпоинту для получения списка водителей"):
        response = requests.get(f'https://apidev.solber.ru{endpoint}', headers=headers)

    with allure.step(f"Проверка статус-кода ответа: {expected_status}"):
        assert response.status_code == expected_status, f"Ожидался статус {expected_status}, но был получен {response.status_code}"

    with allure.step("Печать тела ответа для отладки"):
        print(response.json())
