#ip_check.py
def is_valid_part(part):
    if part.isdecimal() and int(part) <= 255:
        return True
    return False


def ip_problem(address):
    if address.count(".") != 3:
        return "it needs exactly 3 dots."

    parts = address.split(".")

    for part in parts:
        if part == "":
            return "a part is empty."

        if not is_valid_part(part):
            return part + " is not a number from 0 to 255."

    return ""


address = input("IPv4 address: ").strip()

problem = ip_problem(address)

if problem == "":
    print(address + " is valid.")
else:
    print("Invalid: " + problem)
