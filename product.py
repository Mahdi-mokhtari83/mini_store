"""Customer account model with salted password hashing."""

from dataclasses import dataclass, field
from typing import Any, Dict, List

import hashlib
import hmac
import os


@dataclass
class Customer:
    """Represent a registered customer and their purchase history."""

    username: str
    salt: str
    password_hash: str

    purchase_history: List[Dict[str, Any]] = field(
        default_factory=list
    )

    @staticmethod
    def create_password_data(password: str) -> tuple[str, str]:
        """Create a random salt and PBKDF2 password hash."""

        salt_bytes = os.urandom(16)

        hash_bytes = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt_bytes,
            200_000,
        )

        return salt_bytes.hex(), hash_bytes.hex()

    @classmethod
    def create(cls, username: str, password: str) -> "Customer":
        """Create a new customer with a hashed password."""

        clean_username = username.strip()

        if not clean_username:
            raise ValueError("Username cannot be empty.")

        if len(clean_username) < 3:
            raise ValueError(
                "Username must contain at least 3 characters."
            )

        if not password:
            raise ValueError("Password cannot be empty.")

        if len(password) < 6:
            raise ValueError(
                "Password must contain at least 6 characters."
            )

        salt, password_hash = cls.create_password_data(password)

        return cls(
            clean_username,
            salt,
            password_hash,
        )

    def verify_password(self, password: str) -> bool:
        """Check a password without storing it in plain text."""

        _, candidate_hash = self._hash_with_existing_salt(password)

        return hmac.compare_digest(
            candidate_hash,
            self.password_hash,
        )

    def _hash_with_existing_salt(
        self,
        password: str,
    ) -> tuple[str, str]:
        """Hash a password using the customer's existing salt."""

        salt_bytes = bytes.fromhex(self.salt)

        hash_bytes = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt_bytes,
            200_000,
        )

        return self.salt, hash_bytes.hex()

    def to_dict(self) -> Dict[str, Any]:
        """Convert customer data to a JSON-compatible dictionary."""

        return {
            "username": self.username,
            "salt": self.salt,
            "password_hash": self.password_hash,
            "purchase_history": self.purchase_history,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Customer":
        """Create a customer from saved JSON data."""

        username = data["username"]
        salt = data["salt"]
        password_hash = data["password_hash"]

        history = data.get("purchase_history", [])

        if not isinstance(username, str) or not username.strip():
            raise ValueError("Invalid customer username.")

        if not isinstance(salt, str):
            raise ValueError("Invalid customer password data.")

        if not isinstance(password_hash, str):
            raise ValueError("Invalid customer password data.")

        if not isinstance(history, list):
            raise ValueError("Invalid purchase history.")

        return cls(
            username.strip(),
            salt,
            password_hash,
            history,
        )