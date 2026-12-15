#username_policy.py
MIN_LENGTH = 3
MAX_LENGTH = 12


def clean(username):
    return username.strip().lower()


def bad_character(username):
    for ch in username:
        if not (ch.isalnum() or ch == "_"):
            return ch
    return ""


def policy_problem(username):
    if len(username) < MIN_LENGTH or len(username) > MAX_LENGTH:
        return "length must be 3 to 12."

    if not username[0].isalpha():
        return "it must start with a letter."

    bad = bad_character(username)

    if bad != "":
        return "the character " + bad + " is not allowed."

    return ""


username = input("New username: ")
username = clean(username)

problem = policy_problem(username)

if problem == "":
    print("Accepted [" + username + "].")
else:
    print("Rejected [" + username + "]: " + problem)
