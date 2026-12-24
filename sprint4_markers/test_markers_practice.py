import pytest
import sys

def get_status():
    return 200

@pytest.mark.smoke
def test_check_status():
    assert get_status() == 200

@pytest.mark.skip(reason = 'Feature not ready')
def test_unimplemented_feature():
    assert False  # Этот assert никогда не должен выполниться

@pytest.mark.skipif(sys.platform == "win32", reason = 'Тест не для Windows')
def test_platform_check():
    assert 2 + 2 == 4

def is_discount_available(total):
    # Учебный баг: по условию скидка доступна от 500 включительно.
    return total > 500

@pytest.mark.xfail(reason = 'Known bug in calculation module, see TICKET-42')
def test_known_bug():
    assert is_discount_available(500) is True

def get_auth_status():
    return 200

@pytest.mark.smoke
@pytest.mark.api
def test_user_authentication():
    assert get_auth_status() == 200