import pytest
import requests


BASE_URL = "https://restful-booker.herokuapp.com"

#Фикстура авторизации
@pytest.fixture
def auth_headers():
    auth = requests.post(
            f"{BASE_URL}/auth",
            json={"username": "admin", "password": "password123"},
            timeout=15
        )
    assert auth.status_code == 200, auth.text
    token = auth.json()["token"]
    assert token, "Нет токена"
    return {"Cookie": f"token={token}"}
    

#Фикстура очистки 
@pytest.fixture
def booking_cleanup(auth_headers):
    booking_ids = []

    yield booking_ids

    for booking_id in booking_ids:
        response = requests.get(
            f'{BASE_URL}/booking/{booking_id}',
            timeout=15
        )

        if response.status_code != 404:
            assert response.status_code == 200, response.text

            deleted = requests.delete(
                f'{BASE_URL}/booking/{booking_id}',
                headers=auth_headers,
                timeout=15
            )

            assert deleted.status_code == 201, deleted.text

#Фикстура создания брони 
@pytest.fixture
def booking(auth_headers, booking_cleanup):
    data = {
        'firstname': 'Timur',
        'lastname': 'Karimov',
        'totalprice': 420,
        'depositpaid': True,
        'bookingdates': {
        'checkin': '2027-08-10',
        'checkout': '2027-08-15',
        },
        'additionalneeds': 'Breakfast'
        }
    response = requests.post(
        f'{BASE_URL}/booking',
        json=data,
        timeout=15
        )
    assert response.status_code == 200, response.text

    booking_id = response.json()["bookingid"]
    booking_cleanup.append(booking_id)
    return {'id': booking_id, 'data': data, 'headers': auth_headers}

