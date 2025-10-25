#!/usr/bin/env python3
"""
Tidal Track Search Tool
Helps you find the right search terms for tracks.
"""

import os
import sys
import tidalapi
from tidal_session import get_tidal_session


def main():
    if len(sys.argv) < 2:
        print("Usage: python search_tracks.py <search query>")
        print("")
        print("Examples:")
        print("  python search_tracks.py \"UNKLE\"")
        print("  python search_tracks.py \"DJ Shadow\"")
        print("  python search_tracks.py \"Rabbit in Your Headlights\"")
        sys.exit(1)

    # Get authenticated session (will auto-load saved session)
    session = get_tidal_session()
    if not session:
        print("❌ Authentication failed. Please check your credentials.")
        sys.exit(1)

    query = " ".join(sys.argv[1:])

    print(f"\n🔍 Searching Tidal for: {query}")
    print("=" * 50)

    # Search for tracks
    try:
        results = session.search(query, models=[tidalapi.Track])

        if not results['tracks']:
            print("❌ No tracks found")
            print("\nTry searching for:")
            print("  - Just the artist name")
            print("  - Just the song name")
            print("  - Different spelling/formatting")
            sys.exit(0)

        tracks = results['tracks'][:20]  # Show top 20
        print(f"\n✅ Found {len(tracks)} tracks:\n")

        for idx, track in enumerate(tracks, 1):
            artist_names = ", ".join([artist.name for artist in track.artists])
            album = track.album.name if track.album else "Unknown Album"
            duration = f"{track.duration // 60}:{track.duration % 60:02d}"

            print(f"{idx:2d}. {track.name}")
            print(f"    Artist: {artist_names}")
            print(f"    Album: {album}")
            print(f"    Duration: {duration}")
            print(f"    ID: {track.id}")
            print()

        print("=" * 50)
        print(f"\n💡 To use any of these tracks, note the exact track name and artist")
        print(f"   Then run: ./create_playlist.sh \"Playlist Name\" \"Artist Track Name\"")
        print()

    except Exception as e:
        print(f"❌ Error searching: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
