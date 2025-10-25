#!/usr/bin/env python3
"""
Delete a Tidal playlist by ID.
"""

import sys
from tidal_session import get_tidal_session


def main():
    if len(sys.argv) < 2:
        print("Usage: python delete_playlist.py <playlist_id>")
        print("")
        print("Example:")
        print("  python delete_playlist.py 12345678-1234-1234-1234-123456789012")
        print("")
        print("To find playlist IDs, run: python list_playlists.py")
        sys.exit(1)

    playlist_id = sys.argv[1]

    # Get authenticated session
    session = get_tidal_session()
    if not session:
        print("❌ Authentication failed")
        sys.exit(1)

    print(f"\n🗑️  Deleting playlist: {playlist_id}")
    print("=" * 50)

    try:
        # Get the playlist first to show its name
        user = session.user
        playlists = user.playlists()

        target_playlist = None
        for playlist in playlists:
            if playlist.id == playlist_id:
                target_playlist = playlist
                break

        if not target_playlist:
            print(f"❌ Playlist with ID '{playlist_id}' not found")
            sys.exit(1)

        print(f"📝 Name: {target_playlist.name}")
        print(f"🎵 Tracks: {target_playlist.num_tracks if hasattr(target_playlist, 'num_tracks') else 'Unknown'}")
        print()

        # Confirm deletion
        confirm = input("⚠️  Are you sure you want to delete this playlist? (yes/no): ").strip().lower()

        if confirm not in ['yes', 'y']:
            print("❌ Deletion cancelled")
            sys.exit(0)

        # Delete the playlist
        target_playlist.delete()

        print("✅ Playlist deleted successfully!")

    except Exception as e:
        print(f"❌ Error deleting playlist: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
