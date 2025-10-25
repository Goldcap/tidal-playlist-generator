#!/usr/bin/env python3
"""
Tidal Session Manager
Handles authentication and session persistence.
"""

import os
import json
import tidalapi
from pathlib import Path
from dotenv import load_dotenv


class TidalSessionManager:
    """Manages Tidal authentication with session persistence."""

    def __init__(self, session_file=None):
        """Initialize the session manager."""
        load_dotenv()

        self.client_id = os.getenv('TIDAL_CLIENT_ID')
        self.client_secret = os.getenv('TIDAL_CLIENT_SECRET')

        if not self.client_id or not self.client_secret:
            raise ValueError("TIDAL_CLIENT_ID and TIDAL_CLIENT_SECRET must be set in .env file")

        # Session file path
        if session_file is None:
            session_file = Path.home() / '.tidal-session.json'
        self.session_file = Path(session_file)

        self.session = tidalapi.Session()

    def load_session(self):
        """Try to load a saved session."""
        if not self.session_file.exists():
            return False

        try:
            with open(self.session_file, 'r') as f:
                session_data = json.load(f)

            # Parse expiry time
            from datetime import datetime
            expiry_time_str = session_data.get('expiry_time')
            if isinstance(expiry_time_str, str):
                expiry_time = datetime.fromisoformat(expiry_time_str)
            else:
                expiry_time = expiry_time_str

            # Restore session using tidalapi's proper method
            self.session.load_oauth_session(
                token_type=session_data.get('token_type'),
                access_token=session_data.get('access_token'),
                refresh_token=session_data.get('refresh_token'),
                expiry_time=expiry_time
            )

            # Check if session is still valid
            if self.session.check_login():
                print("✅ Loaded existing session")
                return True
            else:
                print("⚠️  Saved session expired, re-authenticating...")
                return False

        except Exception as e:
            print(f"⚠️  Could not load session: {e}")
            import traceback
            traceback.print_exc()
            return False

    def save_session(self):
        """Save the current session."""
        try:
            session_data = {
                'access_token': self.session.access_token,
                'refresh_token': self.session.refresh_token,
                'token_type': self.session.token_type,
                'expiry_time': self.session.expiry_time.isoformat() if hasattr(self.session.expiry_time, 'isoformat') else str(self.session.expiry_time)
            }

            with open(self.session_file, 'w') as f:
                json.dump(session_data, f, indent=2)

            # Set restrictive permissions
            os.chmod(self.session_file, 0o600)

            print(f"✅ Session saved to {self.session_file}")
            return True

        except Exception as e:
            print(f"⚠️  Could not save session: {e}")
            return False

    def authenticate(self, force=False):
        """
        Authenticate with Tidal.
        If force=True, will re-authenticate even if session exists.
        """
        # Try to load existing session first
        if not force and self.load_session():
            return True

        print("\n🎵 Tidal Authentication")
        print("=" * 50)

        # Use OAuth2 authentication
        login, future = self.session.login_oauth()

        print(f"\n🔐 Please visit this URL to authorize:\n{login.verification_uri_complete}")
        print(f"\nOr go to: {login.verification_uri}")
        print(f"And enter code: {login.user_code}")
        print("\nWaiting for authorization...")

        # Wait for user to authorize
        try:
            future.result()
        except Exception as e:
            print(f"❌ Authentication failed: {e}")
            return False

        if self.session.check_login():
            user = self.session.user
            print(f"✅ Successfully logged in as: {user.name if hasattr(user, 'name') else 'User'}")

            # Save session for future use
            self.save_session()
            return True
        else:
            print("❌ Authentication failed")
            return False

    def get_session(self):
        """Get the authenticated session."""
        return self.session


def get_tidal_session(force_auth=False):
    """
    Convenience function to get an authenticated Tidal session.
    Returns a tidalapi.Session object or None if authentication fails.
    """
    manager = TidalSessionManager()

    if manager.authenticate(force=force_auth):
        return manager.get_session()

    return None


if __name__ == "__main__":
    # Test authentication
    import sys

    force = '--force' in sys.argv

    print("Testing Tidal session management...")
    print("")

    session = get_tidal_session(force_auth=force)

    if session:
        print("\n✅ Session ready!")
        print(f"   User: {session.user.name if hasattr(session.user, 'name') else 'Unknown'}")
        print(f"   User ID: {session.user.id if hasattr(session.user, 'id') else 'Unknown'}")
    else:
        print("\n❌ Failed to get session")
        sys.exit(1)
