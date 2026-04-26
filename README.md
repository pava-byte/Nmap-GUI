# Nmap GUI Tool - Metasploit-Style Scanner 🛡️

Interactive text-based interface for Nmap with menu-driven navigation and keyboard shortcuts (1-9), inspired by Metasploit and SET.

## Features ✨

- 🎯 **Menu System** - Options 1-8 with descriptions  
- 🚀 **Multiple Scan Modes** - SYN, TCP, UDP, ACK, Aggressive  
- ⚡ **Timing Control** - T0 (Paranoid) to T5 (Insane)  
- 📤 **Output Formats** - XML, JSON, Grepable, All  
- 🔍 **Host Discovery** - Ping, ARP, ICMP, TCP SYN/ACK  
- 🛡️ **Evasion** - Fragmentation, Proxy, Randomize  
- 🖥️ **CLI Batch Mode** - Automated scanning  

## Installation 📦

### For Kali Linux / Ubuntu / Debian

```bash
# Make script executable and run
chmod +x setup.sh
sudo ./setup.sh

# Or use the quick install
sudo bash install-nmap-gui.sh
```

### Build DEB Package

```bash
# Make script executable
chmod +x build-deb.sh

# Build .deb file
sudo ./build-deb.sh

# Install the package
sudo dpkg -i nmap-exploit-gui_2.0.0_all.deb
```

### Manual Installation

```bash
# Copy executable
cp nmap-gui.py /usr/local/bin/nmap-gui
chmod +x /usr/local/bin/nmap-gui

# Install dependencies
sudo apt update && sudo apt install nmap python3 python3-pip -y
pip3 install urwid
```

## Usage 🎮

### Interactive Mode (GUI)

```bash
nmap-gui
```

**Menu Navigation:**
1. Enter target IP/domain
2. Select scan mode (SYN, TCP, UDP, etc.)
3. Choose timing (T0-T5)
4. Set output file/format
5. Configure discovery options
6. Enable evasion techniques
7. Run scan
8. Exit

### Command-Line Arguments

```bash
# Quick scan
nmap-gui --target 192.168.1.1

# With specific options
nmap-gui --target 10.0.0.0/24 --port 80,443,8080 --verbose

# Batch mode with output
nmap-gui --target 192.168.1.1 --output /tmp/scan.xml --os-detect

# Use SYN scan with aggressive mode
nmap-gui --target 192.168.1.1 --syn --aggressive
```

### Supported Arguments

| Flag | Description |
|------|-------------|
| `--target` | IP/hostname/CIDR range |
| `--port` | Ports to scan (comma-separated) |
| `--output` | Output filename |
| `--verbose` | Enable verbose mode |
| `--os-detect` | Enable OS detection |
| `--service-detect` | Enable version detection |
| `--syn` | SYN scan (stealth) |
| `--tcp` | TCP connect scan |
| `--udp` | UDP scan |
| `--aggressive` | Aggressive scan (-A) |
| `--batch` | Automatic mode |

## Examples 💡

### SYN Scan on Specific Ports
```
Menu: 1 → Target: 192.168.1.100
Menu: 2 → Select: SYN Scan
Menu: 1 → Ports: 22,80,443,8080
Menu: 7 → Run
```

### Full TCP Connect + Version Detection
```
Menu: 1 → Target: 10.0.0.1
Menu: 2 → Select: TCP Connect, Enable Version Detection
Menu: 3 → Timing: T3 (Normal)
Menu: 7 → Run
```

### UDP Scan with Fast Timing
```
Menu: 1 → Target: 192.168.1.0/24
Menu: 1 → Ports: 53,123,161
Menu: 2 → Select: UDP Scan
Menu: 3 → Timing: T4 (Fast)
Menu: 7 → Run
```

### Aggressive Scan with Firewall Evasion
```
Menu: 1 → Target: 192.168.1.1
Menu: 2 → Select: Aggressive Scan
Menu: 6 → Enable: Fragmentation (-f)
Menu: 3 → Set: Randomize Hosts
Menu: 7 → Run
```

## Menu Options Reference 📋

### Menu 1: Target Settings
- **1**: Target IP/Domain (required)
- **2**: Specific Ports (e.g., 80,443,8080)
- **3**: Top Ports (e.g., 100, 1000)
- **4**: Network Interface (e.g., eth0)

### Menu 2: Scan Modes
- **1**: SYN Scan (-sS) - stealth
- **2**: TCP Connect (-sT)
- **3**: UDP Scan (-sU)
- **4**: Service Version (-sV)
- **5**: OS Detection (-O)
- **6**: Aggressive (-A)
- **7**: Banner Detection
- **8**: ACK Scan
- **9**: Window Scan

### Menu 3: Timing Options
- **1**: T0 - Paranoid (slow)
- **2**: T1 - Sneaky (slow)
- **3**: T2 - Polite (slow)
- **4**: T3 - Normal (default)
- **5**: T4 - Fast (quick)
- **6**: T5 - Insane (very fast)
- **7**: Max Rate (packets/sec)

### Menu 4: Output Settings
- **X**: XML Output (-oX)
- **G**: Grepable (-oG)
- **A**: All Formats (-oA)
- **J**: JSON Output

### Menu 5: Discovery Options
- **P**: Ping Scan (-sn)
- **N**: No Ping (-Pn)
- **A**: ARP Discovery (-PR)
- **E**: ICMP Echo (-PE)
- **S**: TCP SYN (-PS)
- **C**: TCP ACK (-PA)

### Menu 6: Firewall Evasion
- **F**: Fragmentation (-f)
- **M**: Custom MTU
- **Y**: Use Proxy
- **T**: Host Timeout
- **R**: Max Retries
- **D**: Scan Delay
- **Z**: Randomize Hosts

### Menu 7: Run Scan
Executes the configured scan

### Menu 8: Exit
Closes the application

## Requirements ⚙️

- **OS**: Linux, WSL, or Unix-like system
- **Python**: 3.6+ with urwid
- **Nmap**: 7.0+
- **Dependencies**: python3, python3-pip, nmap

## License 📄

This tool is provided for educational and authorized penetration testing purposes only.

## Disclaimer ⚠️

Use only on networks you own or have explicit permission to test. Unauthorized scanning may be illegal in your jurisdiction.

## Support 📞

For issues, feature requests, or contributions:
- GitHub: [project]/issues  
- Email: security@tools.local  

---

**Made for the Security Community ❤️**  
Version 2.0.0 | April 2026
