#!/usr/bin/env python3
"""
List all Tidal playlists for the authenticated user.
"""

import sys
from tidal_session import get_tidal_session
from collections import defaultdict


def main():
    # Get authenticated session
    session = get_tidal_session()
    if not session:
        print("❌ Authentication failed")
        sys.exit(1)

    print("\n🎵 Your Tidal Playlists")
    print("=" * 70)

    try:
        # Get user playlists
        user = session.user
        playlists = user.playlists()

        if not playlists:
            print("No playlists found")
            return

        # Track duplicates
        playlist_names = defaultdict(list)

        print(f"\nFound {len(playlists)} playlists:\n")

        for idx, playlist in enumerate(playlists, 1):
            num_tracks = playlist.num_tracks if hasattr(playlist, 'num_tracks') else 'Unknown'
            created = playlist.created if hasattr(playlist, 'created') else 'Unknown'

            print(f"{idx:3d}. {playlist.name}")
            print(f"     ID: {playlist.id}")
            print(f"     Tracks: {num_tracks}")
            print(f"     Created: {created}")
            print()

            # Track by name for duplicate detection
            playlist_names[playlist.name].append({
                'index': idx,
                'id': playlist.id,
                'num_tracks': num_tracks,
                'created': created
            })

        # Report duplicates
        duplicates = {name: playlists for name, playlists in playlist_names.items() if len(playlists) > 1}

        if duplicates:
            print("=" * 70)
            print(f"\n⚠️  Found {len(duplicates)} duplicate playlist names:")
            print()

            for name, dup_playlists in duplicates.items():
                print(f"📝 '{name}' - {len(dup_playlists)} copies:")
                for pl in dup_playlists:
                    print(f"   #{pl['index']} - ID: {pl['id']}, Tracks: {pl['num_tracks']}, Created: {pl['created']}")
                print()

            print("💡 To delete duplicates, use: python delete_playlist.py <playlist_id>")
            print("   Or use: python cleanup_duplicates.py (to automatically keep newest)")

    except Exception as e:
        print(f"❌ Error listing playlists: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
