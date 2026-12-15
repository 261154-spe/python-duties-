
def border(width):
    print("+" + "-" * (width + 2) + "+")


def show_box(text):
    border(len(text))
    print("| " + text + " |")
    border(len(text))


def show_menu():
    print("SECURITY TOOLKIT")
    print("1. Check Port")
    print("2. Check Password")
    print("3. Check PIN")
    print("4. Exit")


def port_range(port):
    if port < 0 or port > 65535:
        return "invalid"
    elif port <= 1023:
        return "system"
    elif port <= 49151:
        return "user"
    else:
        return "dynamic"


def check_port():
    port = int(input("Port: "))
    result = port_range(port)
    show_box(f"Port {port}: {result}")


def password_problem(password, username):
    if len(password) < 8:
        return "Too short"
    elif password == username:
        return "Same as username"
    else:
        return ""


def check_password():
    username = input("Username: ")
    password = input("Password: ")

    problem = password_problem(password, username)

    if problem == "":
        show_box("Password accepted")
    else:
        show_box("Rejected: " + problem)


def days_to_guess(digits, per_second):
    total = 10 ** digits
    seconds = total // per_second
    days = seconds // 86400
    return days


def check_pin():
    digits = int(input("PIN digits: "))
    speed = int(input("Guesses per second: "))

    days = days_to_guess(digits, speed)

    show_box(f"{digits} digits: {days} days")


show_menu()

choice = input("Choose: ")

if choice == "1":
    check_port()
elif choice == "2":
    check_password()
elif choice == "3":
    check_pin()
elif choice == "4":
    print("Goodbye")
else:
    print("Invalid choice")
