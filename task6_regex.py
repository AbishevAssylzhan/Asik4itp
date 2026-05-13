import re


text = "Welcome to Python 3.11"

match = re.search(r"\d+\.\d+", text)

if match:
    print("Version:", match.group())


def validate_username(username):
    pattern = r"^[A-Za-z][A-Za-z0-9_]{2,}$"
    return re.match(pattern, username) is not None


print(validate_username("Aknazar_123"))
print(validate_username("123Aknazar"))


text = "Contact us at support@aitu.edu.kz or admin@python.org for help."

emails = re.findall(r"\w+@\w+\.\w+|\w+@\w+\.\w+\.\w+", text)
print(emails)


text = "Call 701-234-5678 or 727-987-6543 for support."

censored = re.sub(r"\d", "*", text)
print(censored)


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


print(validate_password("Hello123!"))
print(validate_password("hello123"))