def is_palindrome(word):
    cleaned = word.lower()
    return cleaned == cleaned[::-1]
print(is_palindrome("Madam"), is_palindrome("Lahore"))