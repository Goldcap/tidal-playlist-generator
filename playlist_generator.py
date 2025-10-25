#!/usr/bin/env python3
"""
Tidal Playlist Generator
Creates playlists based on a starter song using Tidal's track radio feature.
"""

import os
import sys
import tidalapi
from dotenv import load_dotenv
from pathlib import Path


class TidalPlaylistGenerator:
    """Generate Tidal playlists based on similar tracks."""

    def __init__(self):
        """Initialize the Tidal session."""
        # Load environment variables
        load_dotenv()

        self.client_id = os.getenv('TIDAL_CLIENT_ID')
        self.client_secret = os.getenv('TIDAL_CLIENT_SECRET')

        if not self.client_id or not self.client_secret:
            raise ValueError("TIDAL_CLIENT_ID and TIDAL_CLIENT_SECRET must be set in .env file")

        # Initialize Tidal session
        self.session = tidalapi.Session()
        self.user = None

    def authenticate(self):
        """Authenticate with Tidal using OAuth2."""
        print("\n🎵 Tidal Playlist Generator")
        print("=" * 50)

        # Use OAuth2 authentication
        login, future = self.session.login_oauth()

        print(f"\n🔐 Please visit this URL to authorize:\n{login.verification_uri_complete}")
        print(f"\nOr go to: {login.verification_uri}")
        print(f"And enter code: {login.user_code}")
        print("\nWaiting for authorization...")

        # Wait for user to authorize
        future.result()

        if self.session.check_login():
            self.user = self.session.user
            print(f"✅ Successfully logged in as: {self.user.name if hasattr(self.user, 'name') else 'User'}")
            return True
        else:
            print("❌ Authentication failed")
            return False

    def search_track(self, query):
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

            return results['tracks'][:10]

        except Exception as e:
            print(f"❌ Error searching: {e}")
            return None

    def get_similar_tracks(self, track_id, limit=50):
        """Get similar tracks using Tidal's track radio."""
        print(f"\n🎶 Finding similar tracks...")

        try:
            similar_tracks = self.session.get_track_radio(track_id, limit=limit)

            if not similar_tracks:
                print("❌ No similar tracks found")
                return []

            print(f"✅ Found {len(similar_tracks)} similar tracks")
            return similar_tracks

        except Exception as e:
            print(f"❌ Error getting similar tracks: {e}")
            return []

    def create_playlist(self, name, description=""):
        """Create a new playlist."""
        print(f"\n📝 Creating playlist: {name}")

        try:
            # Get user playlists to access creation method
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

        # Step 1: Search for starter song
        tracks = self.search_track(starter_song_query)
        if not tracks:
            return False

        # Let user select the track
        print("\n👉 Select the track number (or 0 to cancel): ", end="")
        try:
            selection = int(input().strip())
            if selection == 0:
                print("❌ Cancelled")
                return False
            if selection < 1 or selection > len(tracks):
                print("❌ Invalid selection")
                return False

            starter_track = tracks[selection - 1]
            print(f"\n✅ Selected: {starter_track.name} - {', '.join([a.name for a in starter_track.artists])}")

        except ValueError:
            print("❌ Invalid input")
            return False

        # Step 2: Get similar tracks
        similar_tracks = self.get_similar_tracks(starter_track.id, limit=num_tracks)
        if not similar_tracks:
            return False

        # Display preview
        print(f"\n📋 Preview of similar tracks:")
        for idx, track in enumerate(similar_tracks[:5], 1):
            artist_names = ", ".join([artist.name for artist in track.artists])
            print(f"{idx}. {track.name} - {artist_names}")
        print(f"... and {len(similar_tracks) - 5} more")

        # Step 3: Create playlist
        description = f"Generated from '{starter_track.name}' by {', '.join([a.name for a in starter_track.artists])}"
        playlist = self.create_playlist(playlist_name, description)
        if not playlist:
            return False

        # Step 4: Add starter track + similar tracks
        all_tracks = [starter_track] + similar_tracks
        success = self.add_tracks_to_playlist(playlist, all_tracks)

        if success:
            print("\n" + "=" * 50)
            print("✅ PLAYLIST GENERATION COMPLETE!")
            print("=" * 50)
            print(f"📝 Playlist: {playlist_name}")
            print(f"🎵 Total tracks: {len(all_tracks)}")
            print(f"🔗 Find it in your Tidal library!")
            return True

        return False


def main():
    """Main entry point."""
    try:
        generator = TidalPlaylistGenerator()

        # Authenticate
        if not generator.authenticate():
            sys.exit(1)

        # Interactive mode
        while True:
            print("\n" + "=" * 50)
            print("🎵 TIDAL PLAYLIST GENERATOR")
            print("=" * 50)

            # Get playlist name
            print("\n📝 Enter playlist name (or 'quit' to exit): ", end="")
            playlist_name = input().strip()

            if playlist_name.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break

            if not playlist_name:
                print("❌ Playlist name cannot be empty")
                continue

            # Get starter song
            print("🎵 Enter starter song (artist and/or track name): ", end="")
            starter_song = input().strip()

            if not starter_song:
                print("❌ Song query cannot be empty")
                continue

            # Get number of tracks
            print("🔢 Number of tracks to add (default 30): ", end="")
            num_tracks_input = input().strip()
            num_tracks = 30
            if num_tracks_input:
                try:
                    num_tracks = int(num_tracks_input)
                    if num_tracks < 1 or num_tracks > 100:
                        print("⚠️  Using default (30). Valid range: 1-100")
                        num_tracks = 30
                except ValueError:
                    print("⚠️  Invalid number. Using default (30)")

            # Generate playlist
            generator.generate_playlist(starter_song, playlist_name, num_tracks)

            # Ask if user wants to create another
            print("\n📝 Create another playlist? (y/n): ", end="")
            again = input().strip().lower()
            if again not in ['y', 'yes']:
                print("👋 Goodbye!")
                break

    except KeyboardInterrupt:
        print("\n\n👋 Interrupted. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
