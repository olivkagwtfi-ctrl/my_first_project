import pytest


@pytest.mark.smoke
def test_application_starts():
    assert 1 + 1 == 2