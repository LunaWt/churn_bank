import re
from collections import Counter

def count_words(text: str) -> tuple[int, int, list[tuple[str, int]]]:
    words = re.sub(r'[^а-яА-ЯA-Za-z0-9\s]', '', text).lower().split()
    counter = Counter(words)
    word_count: int = len(words)
    unique_word_count: int = len(counter)
    most_common: list[tuple[str, int]] = counter.most_common(3)

    return word_count, unique_word_count, most_common
