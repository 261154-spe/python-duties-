# Login Decision

username = input("Username: ")
failed = int(input("Failed attempts: "))
password = input("Password: ")

if failed >= 5:
    print("Account locked.")
elif username != "analyst":
    print("Unknown user.")
elif password == "Blue#Falcon72":
    print("Access granted.")
else:
    print("Access denied. Attempts left:", 5 - failed - 1)