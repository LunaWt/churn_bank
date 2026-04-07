def is_palindrome(text: str) -> bool:
    cleared = ''.join(ch.lower() for ch in text if ch.isalnum())
    left = 0
    right = len(cleared) - 1
    

    while left < right:
        if cleared[left] != cleared[right]:
            return False
        left += 1
        right -= 1
    
    return True