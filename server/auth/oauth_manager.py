"""OAuth session manager for E*TRADE API."""
import webbrowser
from typing import Optional, Tuple
from rauth import OAuth1Service
from server.auth.token_store import TokenStore
from server.config import Config
import logging

logger = logging.getLogger(__name__)


class OAuthSessionManager:
    """Manages OAuth 1.0 sessions for E*TRADE API."""

    def __init__(self, config: Config):
        self.config = config
        self.token_store = TokenStore(config.token_file_path)
        self._session: Optional[OAuth1Service] = None

        # Initialize OAuth service
        self.oauth_service = OAuth1Service(
            name="etrade",
            consumer_key=config.consumer_key,
            consumer_secret=config.consumer_secret,
            request_token_url="https://api.etrade.com/oauth/request_token",
            access_token_url="https://api.etrade.com/oauth/access_token",
            authorize_url="https://us.etrade.com/e/t/etws/authorize?key={}&token={}",
            base_url="https://api.etrade.com"
        )

    def get_session(self) -> OAuth1Service:
        """
        Get authenticated OAuth session.
        Returns cached session if available, otherwise initiates OAuth flow.
        """
        # Try to load existing tokens
        tokens = self.token_store.load_tokens()

        if tokens:
            logger.info("Loaded existing OAuth tokens")
            access_token, access_token_secret = tokens
            self._session = self.oauth_service.get_session((access_token, access_token_secret))
            return self._session

        # No tokens found, need to authenticate
        logger.warning("No valid tokens found. Please run OAuth setup first.")
        raise RuntimeError(
            "OAuth tokens not found. Run: python -m server.auth.setup"
        )

    def perform_oauth_flow(self) -> Tuple[str, str]:
        """
        Perform interactive OAuth 1.0 flow.
        Returns (access_token, access_token_secret)
        """
        logger.info("Starting OAuth flow")

        # Step 1: Get request token
        request_token, request_token_secret = self.oauth_service.get_request_token(
            params={"oauth_callback": "oob", "format": "json"}
        )

        # Step 2: Get user authorization
        authorize_url = self.oauth_service.authorize_url.format(
            self.oauth_service.consumer_key, request_token
        )

        print(f"\nOpening browser for E*TRADE authorization...")
        print(f"If browser doesn't open, visit: {authorize_url}\n")

        webbrowser.open(authorize_url)
        verification_code = input("Enter verification code from browser: ").strip()

        # Step 3: Exchange for access token
        session = self.oauth_service.get_auth_session(
            request_token,
            request_token_secret,
            params={"oauth_verifier": verification_code}
        )

        # Extract access token and secret
        access_token = session.access_token
        access_token_secret = session.access_token_secret

        # Save tokens
        self.token_store.save_tokens(access_token, access_token_secret)

        logger.info("OAuth flow completed successfully")
        return access_token, access_token_secret
