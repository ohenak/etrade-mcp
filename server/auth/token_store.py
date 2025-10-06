"""Secure token storage for OAuth credentials."""
import json
import os
from pathlib import Path
from typing import Optional, Tuple
from cryptography.fernet import Fernet
import logging

logger = logging.getLogger(__name__)


class TokenStore:
    """Stores OAuth tokens securely."""

    def __init__(self, token_file_path: str = ".etrade_tokens.enc"):
        self.token_file = Path(token_file_path)
        self.key = self._get_or_create_key()
        self.cipher = Fernet(self.key)

    def _get_or_create_key(self) -> bytes:
        """Get encryption key from environment or create new one."""
        key_str = os.environ.get("ETRADE_TOKEN_KEY")

        if key_str:
            return key_str.encode()

        # Generate new key for development
        key = Fernet.generate_key()
        logger.warning(
            "No ETRADE_TOKEN_KEY found in environment. "
            "Generated temporary key. Set ETRADE_TOKEN_KEY in production."
        )
        logger.warning(f"Temporary key (save to .env): ETRADE_TOKEN_KEY={key.decode()}")
        return key

    def save_tokens(self, access_token: str, access_token_secret: str) -> None:
        """Save OAuth tokens to encrypted file."""
        data = {
            "access_token": access_token,
            "access_token_secret": access_token_secret
        }

        # Encrypt and save
        encrypted_data = self.cipher.encrypt(json.dumps(data).encode())
        self.token_file.write_bytes(encrypted_data)

        logger.info(f"Tokens saved to {self.token_file}")

    def load_tokens(self) -> Optional[Tuple[str, str]]:
        """Load OAuth tokens from encrypted file."""
        if not self.token_file.exists():
            return None

        try:
            # Read and decrypt
            encrypted_data = self.token_file.read_bytes()
            decrypted_data = self.cipher.decrypt(encrypted_data)
            data = json.loads(decrypted_data.decode())

            access_token = data.get("access_token")
            access_token_secret = data.get("access_token_secret")

            if access_token and access_token_secret:
                return (access_token, access_token_secret)

            return None

        except Exception as e:
            logger.error(f"Error loading tokens: {e}")
            return None

    def clear_tokens(self) -> None:
        """Delete stored tokens."""
        if self.token_file.exists():
            self.token_file.unlink()
            logger.info("Tokens cleared")
