import random
import string

def generate_password(length):
    if length < 4:
        print("Password length should be at least 4")
        return

    # character groups
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    # ensure at least one from each category
    password = [
        random.choice(lower),
        random.choice(upper),
        random.choice(digits),
        random.choice(symbols)
    ]

    # remaining characters
    all_chars = lower + upper + digits + symbols
    for _ in range(length - 4):
        password.append(random.choice(all_chars))

    # shuffle to make it random
    random.shuffle(password)

    # convert list to string
    final_password = "".join(password)
    
    print("Generated Password:", final_password)


# user input
try:
    length = int(input("Enter password length: "))
    generate_password(length)
except ValueError:
    print("Please enter a valid number")
