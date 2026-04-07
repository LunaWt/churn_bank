def sliding_window(text: str) -> int:
    left = 0
    max_length = 0
    chars_in_window = set()

    for right in range(len(text)):
        current_char = text[right]

        while current_char in chars_in_window:
            chars_in_window.remove(text[left])
            left += 1

        chars_in_window.add(text[right])

        current_length = right - left + 1
        max_length = max(max_length, current_length)

    return max_length



