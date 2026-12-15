
def long_enough(password):
    if len(password) >= 8:
        return True
    else:
        return False


def differs_from_username(password, username):
    if password != username:
        return True
    else:
        return False


def password_ok(password, username):
    if long_enough(password) and differs_from_username(password, username):
        return True
    else:
        return False


username = input("Username: ")
password = input("Password: ")

if password_ok(password, username):
    print("Password accepted.")
else:
    print("Password rejected.")
