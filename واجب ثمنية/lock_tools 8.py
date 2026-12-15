
def is_locked(failed, max_tries=3):
    if failed >= max_tries:
        return True
    else:
        return False


def tries_left(failed, max_tries=3):
    return max_tries - failed


def status(failed):
    if failed >= 3:
        return "locked"
    else:
        return "active"


print(is_locked(2))
print(is_locked(3))
print(is_locked(3, 5))
print(tries_left(1))
print(tries_left(7))
print(status(1))
print(status(4))
