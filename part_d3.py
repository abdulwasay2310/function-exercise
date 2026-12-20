def longest_word(*words):
    return max(words, key=len)

print(longest_word("tea", "programming", "code"))
