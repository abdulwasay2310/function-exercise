def is_long_enough(p):
    return len(p) >= 8

def has_digit(p):
    for ch in p:
        if ch.isdigit():
            return True
    return False

def has_capital(p):
    for ch in p:
        if ch.isupper():
            return True
    return False

def check_password(p):
    if not is_long_enough(p):
        return "Weak: too short"
    if not has_digit(p):
        return "Weak: add a number"
    if not has_capital(p):
        return "Weak: add a capital letter"
    return "Strong"

print(check_password("abc"))
print(check_password("abcdefgh"))
print(check_password("abcdefg1"))
print(check_password("Rohi2026x"))