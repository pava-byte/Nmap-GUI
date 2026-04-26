#!/bin/bash
# Main setup and installation script

echo "╔══════════════════════════════════════════════════════════╗"
echo "║       Nmap GUI Tool - Installation & Setup                ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo ""

# Check if running on Windows with WSL or Linux
if [[ -f /proc/version ]]; then
    echo "[+] Detected Linux/WSL environment"
else
    echo "[-] This tool requires Linux or WSL"
    echo "    For Windows, run in WSL or use: pip install urwid"
    exit 1
fi

# Install dependencies
echo "[+] Installing dependencies..."
apt-get update -qq 2>/dev/null

# Install nmap
if ! command -v nmap &>/dev/null; then
    echo "[+] Installing nmap..."
    apt-get install -y -qq nmap 2>/dev/null
fi

# Install Python 3 and pip
echo "[+] Checking Python 3..."
apt-get install -y -qq python3 python3-pip 2>/dev/null

# Install urwid
echo "[+] Installing Python urwid..."
pip3 install urwid 2>/dev/null || pip install urwid

# Install pip if missing
if ! command -v pip3 &>/dev/null; then
    apt-get install -y -qq python3-pip 2>/dev/null
fi

# Check for nmap-gui.py
if [[ -f nmap-gui.py ]]; then
    echo "[+] Found nmap-gui.py"
    cp nmap-gui.py /usr/local/bin/nmap-gui
    chmod +x /usr/local/bin/nmap-gui
else
    echo "[+] Copying from original location..."
    cp "$(dirname "$0")/nmap-gui.py" /usr/local/bin/nmap-gui 2>/dev/null || {
        echo "[-] ERROR: nmap-gui.py not found!"
        echo "    Please place nmap-gui.py in the current directory"
        exit 1
    }
fi

# Create desktop entry
mkdir -p /usr/share/applications
cat > /usr/share/applications/nmap-gui.desktop << 'EOF'
[Desktop Entry]
Name=Nmap Exploit GUI
Comment=Interactive Nmap Scanner with TUI
Exec=nmap-gui
Icon=utilities-terminal
Terminal=true
Type=Application
Categories=Network;Security;
Keywords=network,scanner,nmap,penetration;
EOF

echo ""
echo "╔══════════════════════════════════════════════════════════╗"
echo "║           INSTALLATION COMPLETE! ✓                        ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo ""
echo "[+] Usage:"
echo "    nmap-gui                    # Launch GUI"
echo "    nmap-gui --target 10.0.0.1  # Batch mode"
echo ""
echo "[+] Press any key to launch Nmap GUI..."
read -n 1 -s
echo ""

# Launch the GUI
nmap-gui
