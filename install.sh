#!/bin/bash
set -e

echo ""
echo "👏  Installing clap..."
echo ""

# Check for Python 3
if ! command -v python3 &>/dev/null; then
    echo "❌  Python 3 is required."
    echo "    Install via Homebrew: brew install python"
    echo "    Or download from: https://python.org"
    exit 1
fi

PYTHON_VERSION=$(python3 -c "import sys; print(sys.version_info.minor)")
if [ "$PYTHON_VERSION" -lt 9 ]; then
    echo "❌  Python 3.9+ is required. You have Python 3.${PYTHON_VERSION}."
    exit 1
fi

# Install
pip3 install clap-launcher --quiet

echo "✅  clap installed!"
echo ""
echo "  Next steps:"
echo "  1. Run 'clap setup'  — pick your apps"
echo "  2. Run 'clap start'  — start listening"
echo ""
echo "  Other commands:"
echo "  clap calibrate       — tune mic sensitivity"
echo "  clap config          — view current settings"
echo ""
