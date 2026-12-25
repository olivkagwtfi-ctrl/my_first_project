# Задание 1. Получаем список бронирований

import requests
import pytest


BASE_URL = "https://restful-booker.herokuapp.com"


def test_get_booking_ids():
    response = requests.get(
        f"{BASE_URL}/booking", 
        timeout=15
        )
    assert response.status_code == 200, response.text
    bookings = response.json()
    assert type(bookings) == list

    for booking in bookings:
        assert type(booking) == dict
        assert "bookingid" in booking
        assert type(booking["bookingid"]) == int


# Задание 2. Создаём и читаем бронирование
def test_create_booking(booking_cleanup):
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

    booking_data = response.json()
    booking_id = booking_data["bookingid"]
    booking_cleanup.append(booking_id)

    assert type(booking_id) == int
    assert booking_data['booking'] == data

    result = requests.get(
        f'{BASE_URL}/booking/{booking_id}',
        timeout=15
    )
    assert result.status_code == 200, result.text
    assert result.json() == data


# Задание 3. Проверяем PartialUpdateBooking
def test_change_patch(booking):
    booking_id = booking['id']
    changes = {
    'firstname': 'Alex',
    'totalprice': 600,
}
    response = requests.patch(
        f'{BASE_URL}/booking/{booking_id}',
        json=changes,
        headers= booking['headers'],
        timeout=15
    )
    assert response.status_code == 200, response.text
    data = response.json()
    assert data['firstname'] == changes['firstname']
    assert data['totalprice'] == changes['totalprice']
    assert data['lastname'] == booking['data']['lastname']
    assert data['depositpaid'] == booking['data']['depositpaid']
    assert data['bookingdates'] == booking['data']['bookingdates']
    assert data['additionalneeds'] == booking['data']['additionalneeds']

    result = requests.get(
        f'{BASE_URL}/booking/{booking_id}',
        timeout=15
        )
    assert result.status_code == 200, result.text
    result_data = result.json()
    assert result_data == data


# Задание 4. Обновление без авторизации
def test_change_patch_without_token(booking):
    booking_id = booking['id']
    changes = {
        'firstname': 'Unauthorized',
    }
    response = requests.patch(
            f'{BASE_URL}/booking/{booking_id}',
            json=changes,
            timeout=15
        )
    assert response.status_code == 403, response.text

    result = requests.get(
        f'{BASE_URL}/booking/{booking_id}',
        timeout=15
    )
    assert result.status_code == 200, result.text
    assert result.json()['firstname'] == booking['data']['firstname']


# Задание 5. Полное обновление
def test_change_put(booking):
    new_data = {
    'firstname': 'Olga',
    'lastname': 'Smirnova',
    'totalprice': 900,
    'depositpaid': False,
    'bookingdates': {
        'checkin': '2027-09-01',
        'checkout': '2027-09-07',
    },
    'additionalneeds': 'Dinner',
}
    booking_id = booking['id']
    response = requests.put(
        f'{BASE_URL}/booking/{booking_id}',
        json=new_data,
        headers=booking['headers'],
        timeout=15
    )
    assert response.status_code == 200, response.text
    assert response.json() == new_data

    result = requests.get(
        f'{BASE_URL}/booking/{booking_id}',
        timeout=15
    )
    assert result.status_code == 200, result.text
    assert result.json() == new_data


# Задание 6. Удаление бронирования
def test_delete_booking_with_token(booking):
    booking_id = booking['id']
    deleted = requests.delete(
        f'{BASE_URL}/booking/{booking_id}',
        headers=booking['headers'],
        timeout=15
    )
    assert deleted.status_code == 201, deleted.text

    result = requests.get(
        f'{BASE_URL}/booking/{booking_id}',
        timeout=15
    )
    assert result.status_code == 404, result.text

# Задание 7. Параметризация PATCH 🌶️
@pytest.mark.parametrize(
    "key, value",
    [
        ('firstname', 'Maria'),
        ('totalprice', 777),
        ('depositpaid', False)

    ]
)
def test_patch_with_params(key, value, booking):
    booking_id = booking['id']
    body = {key: value}
    expected_data = booking['data'].copy()
    expected_data[key] = value

    response = requests.patch(
        f'{BASE_URL}/booking/{booking_id}',
        json = body,
        headers=booking['headers'],
        timeout=15
    )
    assert response.status_code == 200, response.text
    result = requests.get(
            f'{BASE_URL}/booking/{booking_id}',
            timeout=15
        )
    assert result.status_code == 200, result.text
    assert result.json() == expected_data

   
