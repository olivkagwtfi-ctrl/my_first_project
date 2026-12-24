import pytest


@pytest.mark.parametrize(
        "n", 
        [pytest.param(3, id = 'positive'),
         pytest.param(-3, id = 'negative'),
         pytest.param(0, id = 'zero')
        ]
        )

def test_multiply_by_zero(n):
    assert n * 0 == 0