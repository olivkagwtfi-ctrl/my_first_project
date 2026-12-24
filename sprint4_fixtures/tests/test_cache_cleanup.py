import pytest


SHARED_CACHE = {}


@pytest.fixture
def clean_cache():
    yield
    SHARED_CACHE.clear()


def test_write_book(clean_cache):
    assert SHARED_CACHE == {}
    SHARED_CACHE["book"] = 5
    assert SHARED_CACHE["book"] == 5


def test_write_pen(clean_cache):
    assert SHARED_CACHE == {}
    SHARED_CACHE["pen"] = 2
    assert SHARED_CACHE["pen"] == 2