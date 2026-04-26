# Nmap GUI Tool Setup Files 🛡️

## Created Files

### Main Application
1. **nmap-exploit.py** - Original CLI tool with interactive commands
2. **nmap-gui.py** - Advanced TUI with menu system and keyboard shortcuts

### Setup Scripts
3. **install-nmap-gui.sh** - Quick installation script
4. **build-deb.sh** - DEB package builder
5. **setup.sh** - Complete installation setup
6. **build-deb-quick.sh** - Quick DEB builder
7. **install-nmap-gui.sh** - Quick installer

### Documentation
8. **README.md** - Comprehensive usage guide
9. **control** - DEB package control file

## Installation (Linux/WSL)

```bash
# Option 1: Quick install
chmod +x install-nmap-gui.sh
sudo ./install-nmap-gui.sh

# Option 2: Manual setup
chmod +x setup.sh
sudo ./setup.sh

# Option 3: Build DEB package
chmod +x build-deb.sh
sudo ./build-deb.sh
sudo dpkg -i nmap-exploit-gui_2.0.0_all.deb
```

## Usage

```bash
# Launch interactive GUI
nmap-gui

# Or use command line
nmap-gui --target 192.168.1.1 --verbose --port 80,443
```

## Menu Navigation (1-8 keys)
1. Target Settings
2. Scan Modes  
3. Timing Options
4. Output Settings
5. Host Discovery
6. Firewall Evasion
7. Run Scan
8. Exit

## Features
- ✅ Metasploit/SET-style interface
- ✅ Multiple scan modes (SYN, TCP, UDP, etc.)
- ✅ Timing control (T0-T5)
- ✅ Output formats (XML, JSON, Grepable)
- ✅ Host discovery options
- ✅ Firewall evasion techniques

## Requirements
- Python 3.6+ with urwid
- Nmap 7.0+
- Linux/WSL

---

**Created for: Linux Nmap Tool with SET/Metasploit Style Interface**
**Date: April 26, 2026**
