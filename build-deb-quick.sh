#!/bin/bash
# Quick DEB package builder

set -e

VERSION="2.0.0"
PKG_DIR="/tmp/nmap-exploit-gui_${VERSION}"

# Create directory structure
mkdir -p "$PKG_DIR/usr/bin"
mkdir -p "$PKG_DIR/DEBIAN"
mkdir -p "$PKG_DIR/usr/share/applications"

# Copy the Python script
cp /root/nmap-gui.py "$PKG_DIR/usr/bin/nmap-gui"
chmod +x "$PKG_DIR/usr/bin/nmap-gui"

# Create control file
cat > "$PKG_DIR/DEBIAN/control" << 'EOF'
Package: nmap-exploit-gui
Version: 2.0.0
Section: utils
Priority: optional
Architecture: all
Depends: python3 (>= 3.6), nmap (>= 7.0), python3-urwid
Maintainer: Security Tools
Description: Nmap Exploit GUI - Interactive Menu-Driven Scanner
 A beautiful text-based interface for Nmap with menu selection,
 multiple scanning modes, timing options, and output formats.
Features:
 - Menu-driven interface with keyboard shortcuts (1-9)
 - Multiple scan modes (SYN, TCP, UDP, etc.)
 - Timing control options (T0-T5)
 - Multi-format output (XML, JSON, Grepable)
 - Host discovery configuration
 - Firewall/IDS evasion techniques
Usage: nmap-gui
EOF

# Create postinst
cat > "$PKG_DIR/DEBIAN/postinst" << 'EOF'
#!/bin/bash
pip3 install urwid 2>/dev/null || pip install urwid
exit 0
EOF
chmod 755 "$PKG_DIR/DEBIAN/postinst"

# Create desktop entry
cat > "$PKG_DIR/usr/share/applications/nmap-gui.desktop" << 'EOF'
[Desktop Entry]
Name=Nmap Exploit GUI
Comment=Interactive Nmap Scanner with TUI
Exec=nmap-gui
Icon=utilities-terminal
Terminal=true
Type=Application
Categories=Network;Security;
EOF

# Build the package
echo "[+] Building DEB package..."
dpkg-deb --build "$PKG_DIR"

echo ""
echo "✓ Package built: nmap-exploit-gui_${VERSION}.deb"
ls -lh "$PKG_DIR.deb"
