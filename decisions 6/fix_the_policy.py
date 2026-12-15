# Fix the Policy

username = input("Username: ")
password = input("New password: ")

if len(password) < 12:
    print("Too short.")
elif password == username:
    print("Same as the username.")

if len(password) >= 16:
    strength = "long"
elif len(password) >= 12:
    strength = "acceptable"
else:
    strength = "short"

print("Length:", len(password), "(" + strength + ")")