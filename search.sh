#!/bin/bash
#
# Tidal Track Search - Bash Wrapper
# Usage: ./search.sh "search query"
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
if [ $# -lt 1 ]; then
    echo -e "${YELLOW}Usage: $0 \"search query\"${NC}"
    echo ""
    echo "Examples:"
    echo "  $0 \"UNKLE\""
    echo "  $0 \"DJ Shadow\""
    echo "  $0 \"Rabbit in Your Headlights\""
    echo ""
    exit 1
fi

SEARCH_QUERY="$*"

# Activate virtual environment and run search script
cd "$SCRIPT_DIR"
source "$VENV_PATH/bin/activate"
python search_tracks.py "$SEARCH_QUERY"
