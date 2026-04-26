import random
import string

def generate_password():
    """
    A simple password generator that takes user input for length and character types,
    ensures at least one of each selected type is included, and prints the result.
    """
    print("--- Simple Password Generator ---")
    
    # Ask the user for the desired password length
    while True:
        try:
            length = int(input("Enter desired password length (minimum 4 recommended): "))
            if length <= 0:
                print("Length must be a positive number.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number.")

    # Ask the user which character types to include
    include_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
    include_lower = input("Include lowercase letters? (y/n): ").lower() == 'y'
    include_digits = input("Include numbers? (y/n): ").lower() == 'y'
    include_special = input("Include special characters? (y/n): ").lower() == 'y'

    # Store character sets and a pool of all possible characters
    char_pool = ""
    password = []

    # Map choices to their respective character sets
    if include_upper:
        char_pool += string.ascii_uppercase
        password.append(random.choice(string.ascii_uppercase))
    if include_lower:
        char_pool += string.ascii_lowercase
        password.append(random.choice(string.ascii_lowercase))
    if include_digits:
        char_pool += string.digits
        password.append(random.choice(string.digits))
    if include_special:
        char_pool += string.punctuation
        password.append(random.choice(string.punctuation))

    # Check if at least one character type was selected
    if not char_pool:
        print("Error: You must select at least one character type to generate a password.")
        return

    # Check if requested length is enough to accommodate selected types
    if length < len(password):
        print(f"Warning: Length is too short for all selected types. Increasing length to {len(password)}.")
        length = len(password)

    # Fill the remaining length with random characters from the entire pool
    remaining_length = length - len(password)
    for _ in range(remaining_length):
        password.append(random.choice(char_pool))

    # Shuffle the list to make the password unpredictable
    random.shuffle(password)

    # Join the list into a single string
    result = "".join(password)

    print("\n" + "="*30)
    print(f"Your Secure Password: {result}")
    print("="*30)

if __name__ == "__main__":
    generate_password()
