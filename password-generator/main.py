import random
import string

def generate_password(length=12, use_upper=True, use_lower=True, use_digits=True, use_special=True):

    characters = ""

    if use_upper:
        characters += string.ascii_uppercase   # A-Z
    if use_lower:
        characters += string.ascii_lowercase   # a-z
    if use_digits:
        characters += string.digits            # 0-9
    if use_special:
        characters += string.punctuation       # !@#$%^&*...

    if not characters:
        raise ValueError("At least one character type must be selected.")

    # Guarantee at least one char from each selected group
    password = []
    if use_upper:
        password.append(random.choice(string.ascii_uppercase))
    if use_lower:
        password.append(random.choice(string.ascii_lowercase))
    if use_digits:
        password.append(random.choice(string.digits))
    if use_special:
        password.append(random.choice(string.punctuation))

    # Fill the rest randomly
    while len(password) < length:
        password.append(random.choice(characters))

    # Shuffle so the guaranteed chars aren't always at the start
    random.shuffle(password)

    return "".join(password)


def main():
    print("=== 🔐 Password Generator ===\n")

    length = int(input("Password length (default 12): ") or 12)
    use_upper   = input("Include uppercase? (y/n, default y): ").lower() != "n"
    use_lower   = input("Include lowercase? (y/n, default y): ").lower() != "n"
    use_digits  = input("Include numbers?   (y/n, default y): ").lower() != "n"
    use_special = input("Include symbols?   (y/n, default y): ").lower() != "n"

    how_many = int(input("How many passwords? (default 1): ") or 1)

    print("\n✅ Generated Passwords:")
    for i in range(how_many):
        pwd = generate_password(length, use_upper, use_lower, use_digits, use_special)
        print(f"  {i+1}. {pwd}")

if __name__ == "__main__":
    main()