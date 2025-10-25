#!/usr/bin/env python3
"""
Tidal Playlist Generator - Automated Version
Creates playlists based on a starter song using Tidal's track radio feature.
Automatically selects the best matching track (no interactive prompts).
"""

import os
import sys
import tidalapi
from tidal_session import get_tidal_session


class TidalPlaylistGeneratorAuto:
    """Generate Tidal playlists based on similar tracks (automated)."""

    def __init__(self, session=None):
        """Initialize with an existing Tidal session or create one."""
        if session:
            self.session = session
        else:
            self.session = get_tidal_session()
            if not self.session:
                raise ValueError("Failed to authenticate with Tidal")

        self.user = self.session.user

    def authenticate(self):
        """Check authentication status."""
        if self.session.check_login():
            print(f"✅ Authenticated as: {self.user.name if hasattr(self.user, 'name') else 'User'}")
            return True
        else:
            print("❌ Authentication failed")
            return False

    def search_track(self, query, auto_select=True):
        """Search for a track by name or artist."""
        print(f"\n🔍 Searching for: {query}")

        try:
            results = self.session.search(query, models=[tidalapi.Track])

            if not results['tracks']:
                print("❌ No tracks found")
                return None

            # Display search results
            print(f"\n📀 Found {len(results['tracks'])} tracks:")
            for idx, track in enumerate(results['tracks'][:10], 1):
                artist_names = ", ".join([artist.name for artist in track.artists])
                duration = f"{track.duration // 60}:{track.duration % 60:02d}"
                print(f"{idx}. {track.name} - {artist_names} [{duration}]")

            if auto_select:
                print(f"\n✅ Auto-selecting first result: {results['tracks'][0].name}")
                return results['tracks'][0]

            return results['tracks'][:10]

        except Exception as e:
            print(f"❌ Error searching: {e}")
            return None

    def get_similar_tracks(self, track, limit=50):
        """Get similar tracks using Tidal's track radio."""
        print(f"\n🎶 Finding similar tracks...")

        try:
            # Use track.get_track_radio() method
            similar_tracks = track.get_track_radio()

            if not similar_tracks:
                print("❌ No similar tracks found")
                return []

            # Limit the results
            similar_tracks = similar_tracks[:limit]

            print(f"✅ Found {len(similar_tracks)} similar tracks")
            return similar_tracks

        except Exception as e:
            print(f"❌ Error getting similar tracks: {e}")
            import traceback
            traceback.print_exc()
            return []

    def create_playlist(self, name, description=""):
        """Create a new playlist."""
        print(f"\n📝 Creating playlist: {name}")

        try:
            playlist = self.user.create_playlist(name, description)
            print(f"✅ Playlist created: {playlist.name}")
            return playlist

        except Exception as e:
            print(f"❌ Error creating playlist: {e}")
            return None

    def add_tracks_to_playlist(self, playlist, tracks):
        """Add tracks to a playlist."""
        print(f"\n➕ Adding {len(tracks)} tracks to playlist...")

        try:
            # Add tracks one by one
            track_ids = [track.id for track in tracks if hasattr(track, 'id')]
            playlist.add(track_ids)
            print(f"✅ Successfully added {len(track_ids)} tracks")
            return True

        except Exception as e:
            print(f"❌ Error adding tracks: {e}")
            return False

    def generate_playlist(self, starter_song_query, playlist_name, num_tracks=30):
        """Generate a complete playlist based on a starter song."""
        print("\n" + "=" * 50)
        print("🎵 PLAYLIST GENERATION STARTED")
        print("=" * 50)

        # Step 1: Search for starter song and auto-select first result
        starter_track = self.search_track(starter_song_query, auto_select=True)
        if not starter_track:
            return False

        print(f"\n✅ Selected: {starter_track.name} - {', '.join([a.name for a in starter_track.artists])}")

        # Step 2: Get similar tracks
        similar_tracks = self.get_similar_tracks(starter_track, limit=num_tracks)
        if not similar_tracks:
            return False

        # Display preview
        print(f"\n📋 Preview of similar tracks:")
        for idx, track in enumerate(similar_tracks[:5], 1):
            artist_names = ", ".join([artist.name for artist in track.artists])
            print(f"{idx}. {track.name} - {artist_names}")
        if len(similar_tracks) > 5:
            print(f"... and {len(similar_tracks) - 5} more")

        # Step 3: Create playlist
        description = f"Generated from '{starter_track.name}' by {', '.join([a.name for a in starter_track.artists])}"
        playlist = self.create_playlist(playlist_name, description)
        if not playlist:
            return False

        # Step 4: Add tracks (track radio already includes the starter track)
        success = self.add_tracks_to_playlist(playlist, similar_tracks)

        if success:
            print("\n" + "=" * 50)
            print("✅ PLAYLIST GENERATION COMPLETE!")
            print("=" * 50)
            print(f"📝 Playlist: {playlist_name}")
            print(f"🎵 Total tracks: {len(similar_tracks)}")
            print(f"🔗 Find it in your Tidal library!")
            return True

        return False


def main():
    """Main entry point for command-line usage."""
    if len(sys.argv) < 3:
        print("Usage: playlist_generator_auto.py <playlist_name> <starter_song> [num_tracks]")
        print("")
        print("Examples:")
        print("  playlist_generator_auto.py \"Creepy UNKLE\" \"UNKLE DJ Shadow\"")
        print("  playlist_generator_auto.py \"Chill Vibes\" \"Radiohead Karma Police\" 50")
        sys.exit(1)

    playlist_name = sys.argv[1]
    starter_song = sys.argv[2]
    num_tracks = int(sys.argv[3]) if len(sys.argv) > 3 else 30

    try:
        generator = TidalPlaylistGeneratorAuto()

        # Authenticate
        if not generator.authenticate():
            sys.exit(1)

        # Generate playlist
        success = generator.generate_playlist(starter_song, playlist_name, num_tracks)

        if success:
            sys.exit(0)
        else:
            sys.exit(1)

    except KeyboardInterrupt:
        print("\n\n👋 Interrupted. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
