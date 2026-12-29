from pwdlib import PasswordHash
from pwdlib.exceptions import HashVerificationError
from app.module.authentication.exceptions import InvalidPasswordException
import hashlib
import hmac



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




def hash_refresh_token(refresh_token: str )-> str:
    return hashlib.sha256(refresh_token.encode("utf-8")).hexdigest()


def verify_refresh_token(
    refresh_token: str,
    token_hash: str,
) -> bool:
    computed_hash = hash_refresh_token(refresh_token)
    return hmac.compare_digest(computed_hash, token_hash)