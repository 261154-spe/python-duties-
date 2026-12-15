# Check PIN

pin = ""
tries = 0

while tries < 3:
    pin = input("PIN: ")

    if pin == "2580":
        print("Access granted.")
        break
    else:
        tries = tries + 1
        print("Wrong PIN. Tries left:", 3 - tries)

if tries == 3 and pin != "2580":
    print("Card blocked.")