import requests
import pytest



# Параметризация теста
@pytest.mark.parametrize("endpoint, expected_status", [
    ("/api/drivers/list", 200),  # Первый набор данных
    ("/api/drivers/invalid", 404),  # Второй набор данных
])
@pytest.mark.smoke
def test_drivers_list(auth_portal, endpoint, expected_status):  # Получение списка всех водителей компании
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {auth_portal}'
    }
    response = requests.get(
        'https://apidev.solber.ru/api/drivers/list',
        headers=headers
    )
    assert response.status_code == expected_status, response.json()
    print(response.json())
