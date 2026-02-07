import re

PASSWORD_RE = re.compile(
    r'^(?=.*[A-Z])'        # at least one uppercase
    r'(?=.*[a-z])'         # at least one lowercase
    r'(?=.*\d)'            # at least one digit
    r'(?=.*[^A-Za-z0-9])'  # at least one special character
    r'\S{8,}$'             # 8+ characters, no spaces
)

def is_valid_password(password):
    return PASSWORD_RE.fullmatch(password) is not None


print("\nChallenge 6: Password")
print(is_valid_password("Passw0rd!"))  # True
print(is_valid_password("password"))   # False
