import pytest


@pytest.fixture
def temp_note(tmp_path):
    path = tmp_path / 'note.txt'
    path.write_text("My test note", encoding="utf-8")
    yield path
    path.unlink(missing_ok=True)
    print("Файл удалён:", not path.exists())


def test_note_text(temp_note):
    assert temp_note.read_text(encoding="utf-8") == "My test note"