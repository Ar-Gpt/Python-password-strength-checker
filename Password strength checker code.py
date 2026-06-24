import re
def check_password_strength(password):
    # Checking if password is at least 8 characters long
    if len(password) < 8:
        print("Password must be at least 8 characters long.")
        return False

    # Checking if password contains at least one uppercase letter
    if not re.search(r'[A-Z]', password):
        print("Password must contain at least one uppercase letter.")
        return False

    # Checking if password contains at least one lowercase letter
    if not re.search(r'[a-z]', password):
        print("Password must contain at least one lowercase letter.")
        return False

    # Checking if password contains at least one digit
    if not re.search(r'\d', password):
        print("Password must contain at least one digit.")
        return False

    # Checking if password contains at least one special character
    if not re.search(r'[!@#$%^&*()-+]', password):
        print("Password must contain at least one special character (!@#$%^&*()-+).")
        return False 

    return True

while True:
    password = input("Enter a password to check its strength: ")
    if check_password_strength(password):
        print("Password is strong.")
        break
    else:
        continue