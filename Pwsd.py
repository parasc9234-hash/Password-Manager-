import secrets
import string

def generate_password(length):
    if length < 4:
        print("Password length must be at least 4")
        return

    # Character sets
    letters = string.ascii_letters      # a-z, A-Z
    digits = string.digits              # 0-9
    symbols = string.punctuation        # special characters

    # Ensure at least one character from each category
    password = [
        secrets.choice(letters),
        secrets.choice(digits),
        secrets.choice(symbols)
    ]

    # Fill remaining length
    all_chars = letters + digits + symbols
    for _ in range(length - 3):
        password.append(secrets.choice(all_chars))

    # Shuffle to avoid predictable order
    secrets.SystemRandom().shuffle(password)

    return ''.join(password)


# ---- Main Program ----
length = int(input("Enter password length: "))
strong_password = generate_password(length)

if strong_password:
    print("Generated Strong Password:", strong_password)

