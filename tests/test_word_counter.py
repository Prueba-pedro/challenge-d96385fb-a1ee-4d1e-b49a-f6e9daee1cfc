import pytest
from src.word_counter import count_words

def test_count_words():
    file_path = 'tests/sample_text.txt'
    expected_result = {'hello': 2, 'world': 1}
    assert count_words(file_path) == expected_result

def test_file_not_found():
    file_path = 'non_existent_file.txt'
    with pytest.raises(FileNotFoundError):
        count_words(file_path)

def test_unsupported_encoding():
    file_path = 'tests/unsupported_encoding.txt'
    with pytest.raises(UnicodeDecodeError):
        count_words(file_path)