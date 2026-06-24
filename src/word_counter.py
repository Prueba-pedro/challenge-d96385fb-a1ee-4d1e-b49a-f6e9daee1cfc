import re
from collections import Counter

def count_words(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        raise FileNotFoundError
    except UnicodeDecodeError:
        raise UnicodeDecodeError
    words = re.findall(r'\b\w+\b', content.lower())
    return Counter(words)