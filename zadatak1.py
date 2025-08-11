import re
from getpass import getpass

def validate_credentials():
    min_username_length = 3
    min_password_length = 8
    username_pattern = r'^[a-zA-Z0-9_]{3,}$'

    def validate_username():
        while True:
            username = input("Unesite username: ")
            if not re.match(username_pattern, username):
                print(f"Username mora sadržavati barem {min_username_length} karaktera "
                      f"(slova, brojeve i/ili podvlake)")
                continue
            return username

    def validate_password_format(password):
        return (len(password) >= min_password_length and
                any(c.isupper() for c in password) and
                any(c.islower() for c in password) and
                any(c.isdigit() for c in password))

    def get_confirmed_password():
        while True:
            password = getpass("Unesite password: ")
            if not validate_password_format(password):
                print(
                    f"Password mora sadržavati barem {min_password_length} karaktera, "
                    f"od kojih najmanje po jednu cifru, te po jedno malo i jedno veliko slovo")
                continue

            confirm_password = getpass("Ponovno unesite password: ")
            if password != confirm_password:
                print("Passwordi se ne podudaraju. Molim, pokušajte ponovno.")
                continue
            return password

    validate_username()
    get_confirmed_password()

    print(f"Uspješna autentifikacija!")
    return True


if __name__ == "__main__":
    validate_credentials()