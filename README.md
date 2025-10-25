# Tidal Playlist Generator

Generate Tidal playlists based on a starter song using Tidal's track radio feature to find similar tracks by style, genre, and mood.

## Features

- 🎵 **Song-based Recommendations** - Provide a starter song and get similar tracks
- 🎨 **Style Matching** - Finds tracks with similar genre, mood, and characteristics
- 📝 **Custom Playlist Names** - Name your playlists however you like
- 🔢 **Configurable Size** - Choose how many tracks to include (1-100)
- 🔐 **OAuth Authentication** - Secure login to your Tidal account
- 💾 **Direct to Library** - Playlists are created directly in your Tidal account

## How It Works

1. **Enter a playlist name** - What do you want to call your new playlist?
2. **Provide a starter song** - Search for any song by name/artist
3. **Select the track** - Choose from search results
4. **Generate playlist** - The tool uses Tidal's track radio to find similar songs
5. **Done!** - Your playlist is created and saved to your Tidal library

## Installation

### Prerequisites

- Python 3.7 or higher
- virtualenvwrapper
- A Tidal account (Premium or HiFi)
- Tidal API credentials (Client ID and Secret)

### Setup

1. **Clone or navigate to this directory**:
   ```bash
   cd /mnt/drivea/html/sites/dev.operis.com/tidal-playlist-generator
   ```

2. **Create and activate virtual environment**:
   ```bash
   mkvirtualenv tidalplaylist
   workon tidalplaylist
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure credentials**:
   - Copy `.env.example` to `.env` (already done)
   - Add your Tidal API credentials to `.env`

## Configuration

Your Tidal API credentials are stored in the `.env` file:

```bash
TIDAL_CLIENT_ID=your_client_id_here
TIDAL_CLIENT_SECRET=your_client_secret_here
```

These credentials are also stored securely in claude-ltm:
- Use `cltm recall "tidal credentials"` to retrieve them
- Use `cltm list --tags "tidal"` to see all Tidal-related memories

## Usage

### Quick Start (Bash Wrapper - Recommended)

The easiest way to create playlists is using the bash wrapper:

```bash
./create_playlist.sh "Playlist Name" "Starter Song" [num_tracks]
```

**Examples:**

```bash
# Create a playlist with default 30 tracks
./create_playlist.sh "Creepy UNKLE" "UNKLE DJ Shadow"

# Create a playlist with 50 tracks
./create_playlist.sh "Chill Vibes" "Radiohead Karma Police" 50
```

The script will:
- Automatically activate the virtual environment
- Search for the starter song
- Auto-select the best match
- Generate similar tracks
- Create the playlist in your Tidal account

### Interactive Mode

For more control over track selection, use the interactive version:

First, activate the virtual environment:

```bash
workon tidalplaylist
```

Then run the script:

```bash
python playlist_generator.py
```

Or:

```bash
./playlist_generator.py
```

### Interactive Workflow

1. **Authenticate** - Follow the OAuth link to authorize the app
2. **Enter playlist name** - e.g., "Chill Vibes Mix"
3. **Enter starter song** - e.g., "Radiohead Karma Police"
4. **Select track** - Choose from the search results
5. **Set number of tracks** - Default is 30, range 1-100
6. **Wait for generation** - The tool finds similar tracks and creates your playlist
7. **Repeat or quit** - Create another playlist or exit

### Example Session

```
🎵 Tidal Playlist Generator
==================================================

🔐 Please visit this URL to authorize:
https://link.tidal.com/XXXXX

✅ Successfully logged in as: Your Name

==================================================
🎵 TIDAL PLAYLIST GENERATOR
==================================================

📝 Enter playlist name: My Awesome Mix

🎵 Enter starter song: The Beatles Hey Jude

🔍 Searching for: The Beatles Hey Jude

📀 Found 10 tracks:
1. Hey Jude - The Beatles [7:08]
2. Hey Jude - Wilson Pickett [5:40]
...

👉 Select the track number: 1

✅ Selected: Hey Jude - The Beatles

🎶 Finding similar tracks...
✅ Found 30 similar tracks

📝 Creating playlist: My Awesome Mix
✅ Playlist created: My Awesome Mix

➕ Adding 31 tracks to playlist...
✅ Successfully added 31 tracks

==================================================
✅ PLAYLIST GENERATION COMPLETE!
==================================================
📝 Playlist: My Awesome Mix
🎵 Total tracks: 31
🔗 Find it in your Tidal library!
```

## Project Structure

```
tidal-playlist-generator/
├── playlist_generator.py       # Interactive CLI application
├── playlist_generator_auto.py  # Automated version (auto-selects tracks)
├── create_playlist.sh          # Bash wrapper for easy playlist creation
├── requirements.txt            # Python dependencies
├── .env                        # API credentials (gitignored)
├── .env.example                # Template for credentials
├── .gitignore                  # Git ignore rules
├── .mcp.json                   # MCP configuration for claude-ltm
└── README.md                   # This file
```

## Dependencies

- **tidalapi** - Python wrapper for Tidal API
- **python-dotenv** - Environment variable management

## Troubleshooting

### Authentication Issues

If you have trouble authenticating:
1. Make sure your credentials are correct in `.env`
2. Check that you have a valid Tidal subscription
3. Try regenerating your API credentials in the Tidal Developer Portal

### No Similar Tracks Found

If track radio returns no results:
1. Try a different starter song
2. Ensure the song is available in Tidal's catalog
3. Some tracks may not have radio/similar tracks available

### API Errors

If you encounter API errors:
1. Check your internet connection
2. Verify your Tidal API credentials are valid
3. Ensure you're not hitting rate limits

## Getting Tidal API Credentials

1. Visit the [Tidal Developer Portal](https://developer.tidal.com/)
2. Create a developer account
3. Register a new application
4. Copy your Client ID and Client Secret
5. Add them to your `.env` file

## Memory Management

This project uses claude-ltm for credential storage:

```bash
# View stored credentials
cltm list --tags "tidal"

# Recall Tidal API info
cltm recall "tidal api"

# Switch to this project context
cltm switch-project tidal-playlist-generator
```

## License

This is a personal project for generating Tidal playlists.

## Credits

Built with:
- [tidalapi](https://github.com/tamland/python-tidal) - Python Tidal API wrapper
- [Tidal API](https://developer.tidal.com/) - Music streaming service API
- [claude-ltm](https://github.com/Goldcap/claude-ltm) - Long-term memory for Claude
