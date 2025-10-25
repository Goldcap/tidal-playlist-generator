#!/usr/bin/env python3
"""
Simple Tidal Authentication Test
Just authenticates and saves the session for future use.
"""

import sys
from tidal_session import get_tidal_session

def main():
    print("🎵 Tidal Authentication Test")
    print("=" * 50)
    print("")

    # Force re-authentication
    force = '--force' in sys.argv or '-f' in sys.argv

    if force:
        print("⚠️  Forcing re-authentication (ignoring saved session)")
        print("")

    # Get authenticated session
    session = get_tidal_session(force_auth=force)

    if session:
        user = session.user
        print("")
        print("=" * 50)
        print("✅ SUCCESS! Authentication complete!")
        print("=" * 50)
        print(f"👤 Logged in as: {user.name if hasattr(user, 'name') else 'User'}")
        print(f"🆔 User ID: {user.id if hasattr(user, 'id') else 'Unknown'}")
        print("")
        print("🎉 Your session is cached in ~/.tidal-session.json")
        print("   All future commands will use this session automatically.")
        print("")
        return True
    else:
        print("❌ Authentication failed - please try again")
        return False

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
