#!/bin/bash
# Complete DEB Package Build Script for Nmap GUI

set -e

VERSION="2.0.0"
PACKAGE_NAME="nmap-exploit-gui"
DEB_FILE="${PACKAGE_NAME}_${VERSION}_all.deb"
PKG_DIR="/tmp/${PACKAGE_NAME}-${VERSION}"

echo "╔══════════════════════════════════════════════════════════╗"
echo "║  Building Nmap GUI DEB Package v${VERSION}                      ║"
echo "╚══════════════════════════════════════════════════════════╝"

# Clean up
rm -rf "$PKG_DIR" /tmp/*.deb
rm -f "$DEB_FILE"

# Create directory structure
mkdir -p "$PKG_DIR/usr/bin"
mkdir -p "$PKG_DIR/usr/share/doc/${PACKAGE_NAME}"
mkdir -p "$PKG_DIR/usr/share/applications"
mkdir -p "$PKG_DIR/DEBIAN"

# Copy the script
if [[ -f /root/nmap-gui.py ]]; then
    cp /root/nmap-gui.py "$PKG_DIR/usr/bin/nmap-gui"
else
    cp /opt/nmap-gui.py "$PKG_DIR/usr/bin/nmap-gui" 2>/dev/null || {
        echo "[-] ERROR: nmap-gui.py not found!"
        echo "    Place the file at /root/nmap-gui.py or /opt/nmap-gui.py"
        exit 1
    }
fi

chmod +x "$PKG_DIR/usr/bin/nmap-gui"

# Setup scripts
cat > "$PKG_DIR/DEBIAN/postinst" << 'EOF'
#!/bin/bash
echo "[+] Configuring nmap-exploit-gui..."

# Install urwid if not present
if ! python3 -c "import urwid" 2>/dev/null; then
    pip3 install urwid 2>/dev/null || pip install urwid
fi

# Verify nmap
if ! command -v nmap &>/dev/null; then
    echo "[!] Warning: nmap not installed. Run: apt install nmap"
fi

echo "[✓] Configuration complete!"
exit 0
EOF

cat > "$PKG_DIR/DEBIAN/prerm" << 'EOF'
#!/bin/bash
echo "[+] Removing nmap-exploit-gui..."
exit 0
EOF

chmod 755 "$PKG_DIR/DEBIAN/postinst"
chmod 755 "$PKG_DIR/DEBIAN/prerm"

# Desktop entry
cat > "$PKG_DIR/usr/share/applications/nmap-gui.desktop" << 'EOF'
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

# Changelog
cat > "$PKG_DIR/usr/share/doc/${PACKAGE_NAME}/changelog.Debian" << 'EOF'
nmap-exploit-gui (2.0.0-1) stable; urgency=medium

  * Menu-driven TUI with keyboard shortcuts
  * Multiple scan modes and timing options
  * Firewall evasion techniques

 -- Security Tools <security@local>  Sat, 26 Apr 2026 12:00:00 +0000
EOF

# Control file
cat > "$PKG_DIR/DEBIAN/control" << 'EOF'
Package: nmap-exploit-gui
Version: 2.0.0
Section: utils
Priority: optional
Architecture: all
Depends: python3 (>= 3.6), nmap (>= 7.0), python3-urwid
Maintainer: Security Tools <security@local>
Description: Nmap Exploit GUI - Interactive Menu-Driven Scanner
 A beautiful text-based interface for Nmap with menu selection,
 multiple scanning modes, timing options, and output formats.
 .
 Features:
 ✓ Menu-driven interface with keyboard shortcuts (1-9)
 ✓ Multiple scan modes (SYN, TCP, UDP, etc.)
 ✓ Timing control options (T0-T5)
 ✓ Multi-format output (XML, JSON, Grepable)
 ✓ Host discovery configuration
 ✓ Firewall/IDS evasion techniques
 .
 Usage: nmap-gui
EOF

echo "[+] Building package..."
dpkg-deb --build "$PKG_DIR"

if [[ -f "$PKG_DIR.deb" ]]; then
    mv "$PKG_DIR.deb" "$DEB_FILE"
    echo ""
    echo "╔══════════════════════════════════════════════════════════╗"
    echo "║         DEB BUILD SUCCESSFUL! ✓                          ║"
    echo "╚══════════════════════════════════════════════════════════╝"
    echo ""
    echo "Package: ${DEB_FILE}"
    ls -lh "$DEB_FILE"
    echo ""
    echo "[+] Install with:"
    echo "    sudo dpkg -i ${DEB_FILE}"
    echo "    (or use sudo bash install-nmap-gui.sh)"
    echo ""
else
    echo "[-] ERROR: Package build failed!"
    exit 1
fi
