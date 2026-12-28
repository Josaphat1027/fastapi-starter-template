from pwdlib import PasswordHash
from pwdlib.exceptions import HashVerificationError
from app.module.authentication.exceptions import InvalidPasswordException
password_hasher = PasswordHash.recommended()


def hash_password(password: str) -> str:
    return password_hasher.hash(password)
        


def verify_and_update_password(
    plain_password: str,
    hashed_password: str,
) -> tuple[bool, str | None]:
    try:
        return password_hasher.verify_and_update(plain_password, hashed_password)
    except HashVerificationError:
        raise InvalidPasswordException()