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

        # Store request token for multi-step OAuth flow
        self._request_token: Optional[str] = None
        self._request_token_secret: Optional[str] = None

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

    def get_authorization_url(self) -> str:
        """
        Step 1: Get authorization URL for user to visit.
        Returns the URL where user should authorize the application.
        """
        logger.info("Getting authorization URL")

        # Get request token
        self._request_token, self._request_token_secret = self.oauth_service.get_request_token(
            params={"oauth_callback": "oob", "format": "json"}
        )

        # Build authorization URL
        authorize_url = self.oauth_service.authorize_url.format(
            self.oauth_service.consumer_key, self._request_token
        )

        logger.info("Authorization URL generated")
        return authorize_url

    def complete_oauth_flow(self, verification_code: str) -> Tuple[str, str]:
        """
        Step 2: Complete OAuth flow with verification code.

        Args:
            verification_code: The code provided by E*TRADE after user authorization

        Returns:
            Tuple of (access_token, access_token_secret)
        """
        if not self._request_token or not self._request_token_secret:
            raise RuntimeError("Must call get_authorization_url() first")

        logger.info("Completing OAuth flow with verification code")

        # Exchange verification code for access token
        session = self.oauth_service.get_auth_session(
            self._request_token,
            self._request_token_secret,
            params={"oauth_verifier": verification_code}
        )

        # Extract access token and secret
        access_token = session.access_token
        access_token_secret = session.access_token_secret

        # Save tokens
        self.token_store.save_tokens(access_token, access_token_secret)

        # Update session
        self._session = session

        # Clear request tokens
        self._request_token = None
        self._request_token_secret = None

        logger.info("OAuth flow completed successfully")
        return access_token, access_token_secret

    def perform_oauth_flow(self) -> Tuple[str, str]:
        """
        Perform interactive OAuth 1.0 flow (legacy method for CLI use).
        Returns (access_token, access_token_secret)
        """
        logger.info("Starting OAuth flow")

        # Step 1: Get authorization URL
        authorize_url = self.get_authorization_url()

        print(f"\nOpening browser for E*TRADE authorization...")
        print(f"If browser doesn't open, visit: {authorize_url}\n")

        webbrowser.open(authorize_url)
        verification_code = input("Enter verification code from browser: ").strip()

        # Step 2: Complete with verification code
        return self.complete_oauth_flow(verification_code)
