#!/bin/bash
#
# Tidal Playlist Generator - Bash Wrapper
# Usage: ./create_playlist.sh "Playlist Name" "Starter Song" [num_tracks]
#

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Check if virtualenv exists
VENV_PATH="$HOME/.virtualenvs/tidalplaylist"
if [ ! -d "$VENV_PATH" ]; then
    echo -e "${RED}❌ Error: Virtual environment 'tidalplaylist' not found${NC}"
    echo "Expected location: $VENV_PATH"
    echo "Please run: mkvirtualenv tidalplaylist"
    exit 1
fi

# Check arguments
if [ $# -lt 2 ]; then
    echo -e "${YELLOW}Usage: $0 \"Playlist Name\" \"Starter Song\" [num_tracks]${NC}"
    echo ""
    echo "Examples:"
    echo "  $0 \"Creepy UNKLE\" \"UNKLE DJ Shadow\""
    echo "  $0 \"Chill Vibes\" \"Radiohead Karma Police\" 50"
    echo ""
    exit 1
fi

PLAYLIST_NAME="$1"
STARTER_SONG="$2"
NUM_TRACKS="${3:-30}"  # Default to 30 if not provided

echo -e "${BLUE}🎵 Tidal Playlist Generator${NC}"
echo "=================================================="
echo -e "📝 Playlist: ${GREEN}$PLAYLIST_NAME${NC}"
echo -e "🎵 Starter Song: ${GREEN}$STARTER_SONG${NC}"
echo -e "🔢 Number of tracks: ${GREEN}$NUM_TRACKS${NC}"
echo "=================================================="
echo ""

# Activate virtual environment and run automated Python script
cd "$SCRIPT_DIR"
source "$VENV_PATH/bin/activate"
python playlist_generator_auto.py "$PLAYLIST_NAME" "$STARTER_SONG" "$NUM_TRACKS"
EXIT_CODE=$?

exit $EXIT_CODE
