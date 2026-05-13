import re


def validate_password(password):
    if len(password) < 8:
        return False
    if re.search(r"[A-Z]", password) is None:
        return False
    if re.search(r"\d", password) is None:
        return False
    if re.search(r"[!@#$%]", password) is None:
        return False

    return True