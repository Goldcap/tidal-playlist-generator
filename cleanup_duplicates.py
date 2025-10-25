#!/usr/bin/env python3
"""
Automatically remove duplicate playlists, keeping the newest one.
"""

import sys
from tidal_session import get_tidal_session
from collections import defaultdict
from datetime import datetime


def main():
    # Get authenticated session
    session = get_tidal_session()
    if not session:
        print("❌ Authentication failed")
        sys.exit(1)

    print("\n🧹 Cleaning up duplicate playlists")
    print("=" * 70)

    try:
        # Get user playlists
        user = session.user
        playlists = user.playlists()

        if not playlists:
            print("No playlists found")
            return

        # Group by name
        playlist_groups = defaultdict(list)

        for playlist in playlists:
            playlist_groups[playlist.name].append(playlist)

        # Find duplicates
        duplicates = {name: pls for name, pls in playlist_groups.items() if len(pls) > 1}

        if not duplicates:
            print("✅ No duplicate playlists found!")
            return

        print(f"\nFound {len(duplicates)} sets of duplicates:\n")

        dry_run = '--dry-run' in sys.argv or '-n' in sys.argv

        if dry_run:
            print("🔍 DRY RUN MODE - No changes will be made\n")

        total_to_delete = 0

        for name, duplicate_playlists in duplicates.items():
            print(f"📝 '{name}' - {len(duplicate_playlists)} copies:")

            # Sort by created date (newest first)
            # If created date is not available, sort by number of tracks
            def sort_key(pl):
                if hasattr(pl, 'created') and pl.created:
                    # Parse created date string to datetime for comparison
                    try:
                        if isinstance(pl.created, str):
                            # Try to parse ISO format
                            return datetime.fromisoformat(pl.created.replace('Z', '+00:00'))
                        return pl.created
                    except:
                        pass
                # Fallback to track count (more tracks = probably newer/better)
                return datetime.min if not hasattr(pl, 'num_tracks') else datetime.fromtimestamp(pl.num_tracks)

            try:
                sorted_playlists = sorted(duplicate_playlists, key=sort_key, reverse=True)
            except:
                # If sorting fails, just use original order
                sorted_playlists = duplicate_playlists

            # Keep the first one (newest/most tracks), delete the rest
            keep_playlist = sorted_playlists[0]
            delete_playlists = sorted_playlists[1:]

            print(f"   ✅ KEEPING:  ID: {keep_playlist.id}, Tracks: {keep_playlist.num_tracks if hasattr(keep_playlist, 'num_tracks') else '?'}, Created: {keep_playlist.created if hasattr(keep_playlist, 'created') else '?'}")

            for pl in delete_playlists:
                print(f"   🗑️  DELETING: ID: {pl.id}, Tracks: {pl.num_tracks if hasattr(pl, 'num_tracks') else '?'}, Created: {pl.created if hasattr(pl, 'created') else '?'}")
                total_to_delete += 1

                if not dry_run:
                    try:
                        pl.delete()
                        print(f"      ✅ Deleted")
                    except Exception as e:
                        print(f"      ❌ Error deleting: {e}")

            print()

        if dry_run:
            print("=" * 70)
            print(f"\n📊 Summary: Would delete {total_to_delete} duplicate playlists")
            print("\n💡 To actually delete them, run without --dry-run flag:")
            print("   python cleanup_duplicates.py")
        else:
            print("=" * 70)
            print(f"\n✅ Cleanup complete! Deleted {total_to_delete} duplicate playlists")

    except Exception as e:
        print(f"❌ Error during cleanup: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
