#!/bin/bash
# Nmap GUI Quick Install Script

echo "╔══════════════════════════════════════════════════════════╗"
echo "║        Nmap GUI Tool - Quick Install v2.0                 ║"
echo "╚══════════════════════════════════════════════════════════╝"

# Check root
if [[ $EUID -ne 0 ]]; then
    echo "[-] Must run as root"
    exit 1
fi

# Install dependencies
echo "[+] Installing dependencies..."
apt-get update -qq
apt-get install -y -qq nmap python3 python3-pip > /dev/null 2>&1

# Install urwid
echo "[+] Installing urwid..."
pip3 install urwid 2>/dev/null || pip install urwid

# Copy executable
echo "[+] Installing nmap-gui..."
if [[ -f nmap-gui.py ]]; then
    cp nmap-gui.py /usr/local/bin/nmap-gui
else
    cp /root/nmap-gui.py /usr/local/bin/nmap-gui 2>/dev/null || {
        echo "[-] Error: nmap-gui.py not found"
        exit 1
    }
fi

chmod +x /usr/local/bin/nmap-gui

# Desktop entry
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
EOF

echo ""
echo "╔══════════════════════════════════════════════════════════╗"
echo "║         INSTALLATION COMPLETE! ✓                          ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo ""
echo "[+] Usage: nmap-gui"
echo "    Or: nmap-gui --target 10.0.0.1 --verbose"
echo ""

# Launch
echo "Press any key to launch..."
read -n 1 -s
nmap-gui
