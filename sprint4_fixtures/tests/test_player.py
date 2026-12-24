import pytest


class Player:
    def __init__(self, name, level):
        self.name = name
        self.level = level


@pytest.fixture
def new_player():
    return Player("Gandalf", 99)


def test_player_data(new_player):
    assert new_player.name == "Gandalf"
    assert new_player.level == 99