import random
import string

def generate_strong_password(length):
    if length < 4:
        return "Password length should be at least 4"

    # Ensure at least one of each type
    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]

    # Fill remaining length
    characters = string.ascii_letters + string.digits + string.punctuation
    password += [random.choice(characters) for _ in range(length - 4)]

    # Shuffle the password
    random.shuffle(password)

    return ''.join(password)

# Input
length = int(input("Enter password length: "))
print("Strong Password:", generate_strong_password(length))