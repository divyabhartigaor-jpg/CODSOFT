import random
import string


def build_character_pool(use_lower, use_upper, use_digits, use_symbols):
    pool = ""
    if use_lower:
        pool += string.ascii_lowercase
    if use_upper:
        pool += string.ascii_uppercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += string.punctuation
    return pool


def generate_password(length, pool):
    return "".join(random.choice(pool) for _ in range(length))


def get_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please answer 'y' or 'n'.")


def get_length():
    while True:
        try:
            length = int(input("Enter desired password length: "))
            if length < 1:
                print("Length must be a positive number.")
                continue
            return length
        except ValueError:
            print("Please enter a valid whole number.")


def main():
    print("===== PASSWORD GENERATOR =====")

    length = get_length()
    use_lower = get_yes_no("Include lowercase letters? (y/n): ")
    use_upper = get_yes_no("Include uppercase letters? (y/n): ")
    use_digits = get_yes_no("Include digits? (y/n): ")
    use_symbols = get_yes_no("Include symbols? (y/n): ")

    pool = build_character_pool(use_lower, use_upper, use_digits, use_symbols)

    if not pool:
        print("You must select at least one character type. Defaulting to letters + digits.")
        pool = build_character_pool(True, True, True, False)

    password = generate_password(length, pool)
    print(f"\nGenerated Password: {password}")


if __name__ == "__main__":
    main()