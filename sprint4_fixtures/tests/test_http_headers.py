import pytest

@pytest.fixture
def http_headers():
    return {"User-Agent": "Mozilla/5.0", "Content-Type": "application/json"}

def test_content_type_header(http_headers):
    assert http_headers['Content-Type'] == "application/json"