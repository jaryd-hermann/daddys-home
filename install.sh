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

# Prefer pipx (handles PATH automatically)
if command -v pipx &>/dev/null; then
    pipx install clap-launcher --quiet
    echo "✅  clap installed via pipx!"
else
    pip3 install clap-launcher --quiet

    # Check if clap is on PATH
    if ! command -v clap &>/dev/null; then
        PYTHON_BIN=$(python3 -c "import sysconfig; print(sysconfig.get_path('scripts', 'posix_user'))")
        echo "⚠️  'clap' was installed to $PYTHON_BIN which is not on your PATH."
        echo ""
        echo "    Add it by running:"
        echo "    echo 'export PATH=\"$PYTHON_BIN:\$PATH\"' >> ~/.zshrc && source ~/.zshrc"
        echo ""
    fi

    echo "✅  clap installed!"
fi

echo ""
echo "  Next steps:"
echo "  1. Run 'clap setup'  — pick your apps"
echo "  2. Run 'clap start'  — start listening"
echo ""
echo "  Other commands:"
echo "  clap calibrate       — tune mic sensitivity"
echo "  clap config          — view current settings"
echo ""
