
LINE = "09:02 FAILED user=Admin ip=192.0.2.7"


def get_time(line):
    # runtime: نحتاج أول 5 أحرف
    return line[0:5]


def get_user(line):
    # semantic: lower ترجع نص جديد
    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]
    user = user.lower()
    return user


def is_failed(line):
    # semantic: البحث حساس لحالة الأحرف
    return "FAILED" in line


def hide_first(user):
    # runtime: النصوص لا يمكن تعديلها مباشرة
    return "*" + user[1:]


print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
print(f"Length: {len(LINE)}")
