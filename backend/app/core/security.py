"""Security helpers: password hashing and login tokens (JWT)."""

import base64
import hashlib
import hmac
import os
from datetime import datetime, timedelta, timezone
from typing import Optional

import jwt

from app.core.config import settings


def _encode(data: bytes) -> str:
    return base64.b64encode(data).decode("utf-8")


def _decode(text: str) -> bytes:
    return base64.b64decode(text.encode("utf-8"))


def hash_password(password: str) -> str:
    """Scramble a password so the real one is never stored."""
    salt = os.urandom(16)  # random extra ingredient, unique for every password
    key = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=2**14, r=8, p=1)
    return f"scrypt${_encode(salt)}${_encode(key)}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Check a typed password against the stored scrambled version."""
    try:
        _, salt_text, key_text = stored_hash.split("$")
        salt = _decode(salt_text)
        expected_key = _decode(key_text)
    except ValueError:
        return False
    new_key = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=2**14, r=8, p=1)
    return hmac.compare_digest(new_key, expected_key)


def create_access_token(user_id: int, role: str) -> str:
    """Create a signed login token that expires after a set time."""
    expires = datetime.now(timezone.utc) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )
    payload = {"sub": str(user_id), "role": role, "exp": expires}
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.JWT_ALGORITHM)


def decode_access_token(token: str) -> Optional[dict]:
    """Return the token's contents, or None if it is fake or expired."""
    try:
        return jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.JWT_ALGORITHM]
        )
    except jwt.PyJWTError:
        return None