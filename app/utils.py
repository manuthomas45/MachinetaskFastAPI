# from passlib.context import CryptContext

# pwd_context = CryptContext(
#     schemes=["bcrypt"],
#     deprecated="auto"
# )

# def hash_password(password: str):
#     return pwd_context.hash(password)

from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def hash_password(password: str):
    # truncate to 72 bytes for bcrypt safety
    return pwd_context.hash(password[:72])