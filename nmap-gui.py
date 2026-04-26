#!/usr/bin/env python3
"""
Nmap GUI Tool - Interactive TUI with menu system
"""

import subprocess
import sys
import os
from datetime import datetime
import urwid

class NmapGUI:
    def __init__(self):
        self.settings = {
            'target': '',
            'port': '',
            'output_file': '',
            'script': '',
            'top_ports': '',
            'rate': '',
            'interface': '',
            'protocol': ''
        }
        
        self.flags = {
            'verbose': False,
            'os_detect': False,
            'service_detect': False,
            'syn_scan': False,
            'tcp_connect': False,
            'udp_scan': False,
            'version': False,
            'aggressive': False,
            'ping': False,
            'no_ping': False
        }
        
        self.timing = ''
        self.scan_type = ''
        
        self.palette = [
            ('body', 'white', 'black'),
            ('_header', 'white', 'dark blue'),
            ('footer', 'white', 'dark green'),
            ('highlight', 'black', 'light blue'),
            ('selected', 'white', 'dark red'),
            ('button', 'white', 'dark blue'),
            ('button_focus', 'white', 'light blue'),
            ('scan_mode', 'light green', 'black'),
            ('timing_mode', 'yellow', 'black'),
            ('output_mode', 'light cyan', 'black'),
            ('discovery_mode', 'light magenta', 'black'),
        ]
    
    def create_header(self):
        header = urwid.AttrMap(urwid.Text([
            ('_header', ' NMAP Exploit GUI v2.0 '),
        ]), '_header')
        return header
    
    def create_main_menu(self):
        menu_items = [
            ('1', 'Target Settings'),
            ('2', 'Scan Modes'),
            ('3', 'Timing Options'),
            ('4', 'Output Settings'),
            ('5', 'Discovery Options'),
            ('6', 'Evasion'),
            ('7', 'Run Scan'),
            ('8', 'Exit'),
        ]
        
        body = []
        body.append(urwid.Text(('body', '\nMAIN MENU\n'), 'center'))
        body.append(urwid.Divider())
        
        for num, desc in menu_items:
            button = urwid.Button(f'[{num}] {desc}')
            button = urwid.AttrMap(button, 'button', 'button_focus')
            body.append(urwid.Padding(button, left=2, right=2))
        
        body.append(urwid.Divider())
        body.append(urwid.Text(('body', '\nCurrent Settings:'), 'center'))
        body.append(urwid.Text(('body', f'  Target: {self.settings["target"] or "Not set"}')))
        body.append(urwid.Text(('body', f'  Ports: {self.settings["port"] or "Not set"}')))
        body.append(urwid.Text(('body', f'  Scan Mode: {self.scan_type or "Default"}')))
        body.append(urwid.Text(('body', f'  Timing: {self.timing or "Normal"}')))
        body.append(urwid.Divider())
        
        return urwid.ListBox(urwid.SimpleListWalker(body))
    
    def create_target_menu(self):
        body = []
        body.append(urwid.Text(('body', '\nTARGET SETTINGS\n'), 'center'))
        body.append(urwid.Divider())
        
        target_edit = urwid.Edit(('body', 'Target (IP/Domain): '), self.settings['target'])
        target_edit = urwid.AttrMap(target_edit, 'edit', 'edit focus')
        body.append(urwid.Padding(target_edit, left=2, right=2))
        
        port_edit = urwid.Edit(('body', 'Ports: '), self.settings['port'])
        port_edit = urwid.AttrMap(port_edit, 'edit', 'edit focus')
        body.append(urwid.Padding(port_edit, left=2, right=2))
        
        top_ports_edit = urwid.Edit(('body', 'Top Ports: '), self.settings['top_ports'])
        top_ports_edit = urwid.AttrMap(top_ports_edit, 'edit', 'edit focus')
        body.append(urwid.Padding(top_ports_edit, left=2, right=2))
        
        interface_edit = urwid.Edit(('body', 'Interface: '), self.settings['interface'])
        interface_edit = urwid.AttrMap(interface_edit, 'edit', 'edit focus')
        body.append(urwid.Padding(interface_edit, left=2, right=2))
        
        body.append(urwid.Divider())
        
        done_btn = urwid.Button('Done')
        done_btn = urwid.AttrMap(done_btn, 'button', 'button_focus')
        body.append(urwid.Padding(done_btn, left=2, right=2))
        
        back_btn = urwid.Button('Back')
        back_btn = urwid.AttrMap(back_btn, 'button', 'button_focus')
        body.append(urwid.Padding(back_btn, left=2, right=2))
        
        return urwid.ListBox(urwid.SimpleListWalker(body))
    
    def create_scan_menu(self):
        scan_modes = [
            ('syn', '-sS (SYN Scan - Stealth)', 'syn_scan'),
            ('tcp', '-sT (TCP Connect)', 'tcp_connect'),
            ('udp', '-sU (UDP Scan)', 'udp_scan'),
            ('version', '-sV (Service Version)', 'version'),
            ('os', '-O (OS Detection)', 'os_detect'),
            ('aggressive', '-A (Aggressive)', 'aggressive'),
            ('banner', '-sV (Banner Detection)', 'banner'),
            ('ack', '-sA (ACK Scan)', 'ack'),
            ('window', '-sW (Window Scan)', 'window'),
        ]
        
        body = []
        body.append(urwid.Text(('body', '\nSCAN MODES\n'), 'center'))
        body.append(urwid.Divider())
        
        for i, (mode, desc, flag) in enumerate(scan_modes, 1):
            status = '✓' if self.flags[flag] else '✗'
            button = urwid.Button(f'[{i}] {status} {desc}')
            button = urwid.AttrMap(button, 'button', 'button_focus')
            body.append(urwid.Padding(button, left=2, right=2))
        
        body.append(urwid.Divider())
        
        custom_script = urwid.Edit(('body', 'Custom Script: '), self.settings['script'])
        custom_script = urwid.AttrMap(custom_script, 'edit', 'edit focus')
        body.append(urwid.Padding(custom_script, left=2, right=2))
        
        body.append(urwid.Divider())
        
        done_btn = urwid.Button('Done')
        done_btn = urwid.AttrMap(done_btn, 'button', 'button_focus')
        body.append(urwid.Padding(done_btn, left=2, right=2))
        
        back_btn = urwid.Button('Back')
        back_btn = urwid.AttrMap(back_btn, 'button', 'button_focus')
        body.append(urwid.Padding(back_btn, left=2, right=2))
        
        return urwid.ListBox(urwid.SimpleListWalker(body))
    
    def create_timing_menu(self):
        timing_opts = [
            ('0', '-T0 (Paranoid)', 'T0'),
            ('1', '-T1 (Sneaky)', 'T1'),
            ('2', '-T2 (Polite)', 'T2'),
            ('3', '-T3 (Normal)', 'T3'),
            ('4', '-T4 (Fast)', 'T4'),
            ('5', '-T5 (Insane)', 'T5'),
        ]
        
        body = []
        body.append(urwid.Text(('body', '\nTIMING OPTIONS\n'), 'center'))
        body.append(urwid.Divider())
        
        rate_edit = urwid.Edit(('body', 'Max Rate (packets/sec): '), self.settings['rate'])
        rate_edit = urwid.AttrMap(rate_edit, 'edit', 'edit focus')
        body.append(urwid.Padding(rate_edit, left=2, right=2))
        
        body.append(urwid.Divider())
        
        for num, desc, timing_val in timing_opts:
            status = '✓' if self.timing == timing_val else '✗'
            button = urwid.Button(f'[{num}] {status} {desc}')
            button = urwid.AttrMap(button, 'button', 'button_focus')
            body.append(urwid.Padding(button, left=2, right=2))
        
        body.append(urwid.Divider())
        
        done_btn = urwid.Button('Done')
        done_btn = urwid.AttrMap(done_btn, 'button', 'button_focus')
        body.append(urwid.Padding(done_btn, left=2, right=2))
        
        back_btn = urwid.Button('Back')
        back_btn = urwid.AttrMap(back_btn, 'button', 'button_focus')
        body.append(urwid.Padding(back_btn, left=2, right=2))
        
        return urwid.ListBox(urwid.SimpleListWalker(body))
    
    def create_output_menu(self):
        output_opts = [
            ('xml', '-oX XML output', 'xml'),
            ('grepable', '-oG Grepable', 'grep'),
            ('all', '-oA All formats', 'all'),
            ('json', '--json JSON output', 'json'),
        ]
        
        body = []
        body.append(urwid.Text(('body', '\nOUTPUT SETTINGS\n'), 'center'))
        body.append(urwid.Divider())
        
        output_edit = urwid.Edit(('body', 'Output Filename: '), self.settings['output_file'])
        output_edit = urwid.AttrMap(output_edit, 'edit', 'edit focus')
        body.append(urwid.Padding(output_edit, left=2, right=2))
        
        body.append(urwid.Divider())
        
        for name, desc, fmt in output_opts:
            status = '✓' if self.flags[name] else '✗'
            button = urwid.Button(f'[{name[0].upper()}] {status} {desc}')
            button = urwid.AttrMap(button, 'button', 'button_focus')
            body.append(urwid.Padding(button, left=2, right=2))
        
        body.append(urwid.Divider())
        
        done_btn = urwid.Button('Done')
        done_btn = urwid.AttrMap(done_btn, 'button', 'button_focus')
        body.append(urwid.Padding(done_btn, left=2, right=2))
        
        back_btn = urwid.Button('Back')
        back_btn = urwid.AttrMap(back_btn, 'button', 'button_focus')
        body.append(urwid.Padding(back_btn, left=2, right=2))
        
        return urwid.ListBox(urwid.SimpleListWalker(body))
    
    def create_discovery_menu(self):
        discovery_opts = [
            ('ping', '-sn (Ping Scan)', 'ping'),
            ('no_ping', '-Pn (No Ping)', 'no_ping'),
            ('arp', '-PR (ARP discovery)', 'arp'),
            ('icmp', '-PE (ICMP echo)', 'icmp_echo'),
            ('icmp_resp', '-PP (ICMP timestamp)', 'icmp_ts'),
            ('tcp_syn', '-PS (TCP SYN)', 'tcp_syn'),
            ('tcp_ack', '-PA (TCP ACK)', 'tcp_ack'),
            ('udp', '-PU (UDP)', 'udp'),
        ]
        
        body = []
        body.append(urwid.Text(('body', '\nHOST DISCOVERY\n'), 'center'))
        body.append(urwid.Divider())
        
        for name, desc, flag in discovery_opts:
            status = '✓' if self.flags[flag] else '✗'
            button = urwid.Button(f'[{name[0].upper()}] {status} {desc}')
            button = urwid.AttrMap(button, 'button', 'button_focus')
            body.append(urwid.Padding(button, left=2, right=2))
        
        body.append(urwid.Divider())
        
        done_btn = urwid.Button('Done')
        done_btn = urwid.AttrMap(done_btn, 'button', 'button_focus')
        body.append(urwid.Padding(done_btn, left=2, right=2))
        
        back_btn = urwid.Button('Back')
        back_btn = urwid.AttrMap(back_btn, 'button', 'button_focus')
        body.append(urwid.Padding(back_btn, left=2, right=2))
        
        return urwid.ListBox(urwid.SimpleListWalker(body))
    
    def create_evasion_menu(self):
        evasion_opts = [
            ('fragment', '-f (Fragment packets)', 'fragment'),
            ('mtu', '--mtu (Custom MTU)', 'mtu'),
            ('proxy', '--proxy (Use proxy)', 'proxy'),
            ('decay', '--host-timeout', 'decay'),
            ('retries', '--max-retries', 'retries'),
            ('delay', '--scan-delay', 'delay'),
            ('random', '--randomize-hosts', 'random'),
            ('same', '--same-order', 'same_order'),
        ]
        
        body = []
        body.append(urwid.Text(('body', '\nFIREWALL EVASION\n'), 'center'))
        body.append(urwid.Divider())
        
        mtu_edit = urwid.Edit(('body', 'MTU: '), '')
        mtu_edit = urwid.AttrMap(mtu_edit, 'edit', 'edit focus')
        body.append(urwid.Padding(mtu_edit, left=2, right=2))
        
        body.append(urwid.Divider())
        
        for name, desc, flag in evasion_opts:
            status = '✓' if self.flags[flag] else '✗'
            button = urwid.Button(f'[{name[0].upper()}] {status} {desc}')
            button = urwid.AttrMap(button, 'button', 'button_focus')
            body.append(urwid.Padding(button, left=2, right=2))
        
        body.append(urwid.Divider())
        
        done_btn = urwid.Button('Done')
        done_btn = urwid.AttrMap(done_btn, 'button', 'button_focus')
        body.append(urwid.Padding(done_btn, left=2, right=2))
        
        back_btn = urwid.Button('Back')
        back_btn = urwid.AttrMap(back_btn, 'button', 'button_focus')
        body.append(urwid.Padding(back_btn, left=2, right=2))
        
        return urwid.ListBox(urwid.SimpleListWalker(body))
    
    def build_command(self):
        cmd = ['nmap']
        
        if self.flags.get('verbose'):
            cmd.append('-v')
        
        if self.flags.get('aggressive'):
            cmd.append('-A')
        
        scan_mode = None
        if self.flags.get('syn_scan'):
            scan_mode = '-sS'
        elif self.flags.get('tcp_connect'):
            scan_mode = '-sT'
        elif self.flags.get('udp_scan'):
            scan_mode = '-sU'
        elif self.flags.get('ack'):
            scan_mode = '-sA'
        elif self.flags.get('window'):
            scan_mode = '-sW'
        
        if scan_mode:
            cmd.append(scan_mode)
        
        if self.timing:
            cmd.append(f'-{self.timing}')
        
        if self.settings.get('target'):
            cmd.append(self.settings['target'])
        
        if self.settings.get('port'):
            cmd.extend(['-p', self.settings['port']])
        
        if self.settings.get('top_ports'):
            cmd.extend(['--top-ports', self.settings['top_ports']])
        
        if self.settings.get('rate'):
            cmd.extend(['--max-rate', self.settings['rate']])
        
        if self.settings.get('interface'):
            cmd.extend(['-e', self.settings['interface']])
        
        if self.settings.get('script'):
            cmd.extend(['--script', self.settings['script']])
        
        if self.settings.get('output_file'):
            output = self.settings['output_file']
            if output.endswith('.xml'):
                cmd.extend(['-oX', output])
            elif output.endswith('.gnmap'):
                cmd.extend(['-oG', output])
            elif output.endswith('.json'):
                cmd.append('--json')
            else:
                cmd.extend(['-oA', output])
        
        discovery = []
        if self.flags.get('ping'):
            discovery.append('-sn')
        elif self.flags.get('no_ping'):
            discovery.append('-Pn')
        
        if discovery:
            cmd.extend(discovery)
        
        return cmd
    
    def run_scan(self):
        cmd = self.build_command()
        cmd_str = ' '.join(cmd)
        
        output_window = urwid.Text(('body', f'\n[+] Executing: {cmd_str}\n'), 'center')
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                output = urwid.Text([
                    ('body', '\n'),
                    ('highlight', '╔════════════════════════════════════╗\n'),
                    ('highlight', '║  SCAN COMPLETED SUCCESSFULLY!       ║\n'),
                    ('highlight', '╚════════════════════════════════════╝\n'),
                ])
                
                if result.stdout:
                    output = urwid.Text([
                        ('body', '\n'),
                        ('highlight', '╔════════════════════════════════════╗\n'),
                        ('highlight', '║  NMAP OUTPUT                       ║\n'),
                        ('highlight', '╚════════════════════════════════════╝\n'),
                        ('body', '\n'),
                        ('body', result.stdout),
                    ])
                
                return output
            else:
                return urwid.Text([
                    ('body', f'\n[-] Scan failed with code {result.returncode}\n'),
                ])
                
        except FileNotFoundError:
            return urwid.Text(['[-] Error: nmap not found. Install nmap first.'])
    
    def run(self):
        self.loop = urwid.MainLoop(
            urwid.Frame(
                header=self.create_header(),
                body=self.create_main_menu(),
                footer=urwid.AttrMap(urwid.Text([
                    ('footer', ' Use arrow keys to navigate |q| to quit ')
                ]), 'footer')
            ),
            palette=self.palette,
            unhandled_input=self.handle_input
        )
        
        self.loop.screen.set_terminal_properties(colors=256)
        self.loop.run()
    
    def handle_input(self, key):
        if key in ['q', 'Q', 'esc']:
            raise urwid.ExitMainLoop()
        elif key in ['1', '2', '3', '4', '5', '6', '7', '8']:
            self.handle_menu_selection(key)
    
    def handle_menu_selection(self, key):
        screens = {
            '1': self.create_target_menu,
            '2': self.create_scan_menu,
            '3': self.create_timing_menu,
            '4': self.create_output_menu,
            '5': self.create_discovery_menu,
            '6': self.create_evasion_menu,
        }
        
        if key in screens:
            self.loop.widget.body = screens[key]()
        elif key == '7':
            if not self.settings['target']:
                self.loop.widget.body = urwid.Text(['[-] Error: No target set!'])
            else:
                output = self.run_scan()
                self.loop.widget.body = urwid.Frame(
                    header=self.create_header(),
                    body=output,
                    footer=urwid.AttrMap(urwid.Text([
                        ('footer', ' Press any key to return to main menu ')
                    ]), 'footer')
                )
        elif key == '8':
            raise urwid.ExitMainLoop()
    
    def setup_menu_handlers(self, screen_func, screen_name):
        def handle_menu_input(key):
            if key in ['q', 'Q', 'esc', 'b', 'B']:
                self.loop.widget.body = self.create_main_menu()
            elif key in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']:
                if screen_name == 'target':
                    self.handle_target_key(key)
                elif screen_name == 'scan':
                    self.handle_scan_key(key)
                elif screen_name == 'timing':
                    self.handle_timing_key(key)
                elif screen_name == 'output':
                    self.handle_output_key(key)
                elif screen_name == 'discovery':
                    self.handle_discovery_key(key)
                elif screen_name == 'evasion':
                    self.handle_evasion_key(key)
            elif key == 'd' or key == 'D':
                if screen_name == 'target':
                    self.loop.widget.body = self.create_main_menu()
                elif screen_name == 'scan':
                    self.loop.widget.body = self.create_main_menu()
                elif screen_name == 'timing':
                    self.loop.widget.body = self.create_main_menu()
                elif screen_name == 'output':
                    self.loop.widget.body = self.create_main_menu()
                elif screen_name == 'discovery':
                    self.loop.widget.body = self.create_main_menu()
                elif screen_name == 'evasion':
                    self.loop.widget.body = self.create_main_menu()
        
        self.loop.unhandled_input = handle_menu_input
    
    def handle_target_key(self, key):
        if key == '1':
            self.loop.widget.body = urwid.Frame(
                header=self.create_header(),
                body=self.create_target_menu(),
                footer=urwid.AttrMap(urwid.Text([
                    ('footer', ' Enter target IP | d/D to done ')
                ]), 'footer')
            )
        elif key == '2':
            self.loop.widget.body = urwid.Frame(
                header=self.create_header(),
                body=self.create_target_menu(),
                footer=urwid.AttrMap(urwid.Text([
                    ('footer', ' Enter ports | d/D to done ')
                ]), 'footer')
            )
    
    def handle_scan_key(self, key):
        scan_map = {
            '1': ('syn_scan', '-sS', 'SYN Scan'),
            '2': ('tcp_connect', '-sT', 'TCP Connect'),
            '3': ('udp_scan', '-sU', 'UDP Scan'),
            '4': ('version', '-sV', 'Service Version'),
            '5': ('os_detect', '-O', 'OS Detection'),
            '6': ('aggressive', '-A', 'Aggressive'),
            '7': ('banner', '-sV', 'Banner'),
            '8': ('ack', '-sA', 'ACK Scan'),
            '9': ('window', '-sW', 'Window Scan'),
        }
        
        if key in scan_map:
            flag, cmd, name = scan_map[key]
            if self.flags.get(flag):
                self.flags[flag] = False
                if flag == 'syn_scan' and self.flags.get('tcp_connect'):
                    self.flags['tcp_connect'] = False
            else:
                self.flags[flag] = True
        
        self.loop.widget.body = self.create_scan_menu()
    
    def handle_timing_key(self, key):
        timing_map = {
            '1': 'T0', '2': 'T1', '3': 'T2', '4': 'T3', '5': 'T4', '6': 'T5'
        }
        
        if key in timing_map:
            self.timing = timing_map[key]
        
        self.loop.widget.body = self.create_timing_menu()
    
    def handle_output_key(self, key):
        output_map = {
            'X': ('xml', 'xml'), 'G': ('grep', 'grep'),
            'A': ('all', 'all'), 'J': ('json', 'json'),
        }
        
        if key.upper() in output_map:
            name, fmt = output_map[key.upper()]
            if self.flags.get(name):
                self.flags[name] = False
            else:
                self.flags[name] = True
        
        self.loop.widget.body = self.create_output_menu()
    
    def handle_discovery_key(self, key):
        discovery_map = {
            'P': ('ping', '-sn'), 'N': ('no_ping', '-Pn'),
            'A': ('arp', '-PR'), 'E': ('icmp_echo', '-PE'),
            'R': ('icmp_ts', '-PP'), 'S': ('tcp_syn', '-PS'),
            'C': ('tcp_ack', '-PA'), 'U': ('udp', '-PU'),
        }
        
        if key.upper() in discovery_map:
            name, cmd = discovery_map[key.upper()]
            if self.flags.get(name):
                self.flags[name] = False
            else:
                self.flags[name] = True
        
        self.loop.widget.body = self.create_discovery_menu()
    
    def handle_evasion_key(self, key):
        evasion_map = {
            'F': ('fragment', '-f'), 'M': ('mtu', '--mtu'),
            'Y': ('proxy', '--proxy'), 'T': ('decay', '--host-timeout'),
            'R': ('retries', '--max-retries'), 'D': ('delay', '--scan-delay'),
            'Z': ('random', '--randomize-hosts'), 'S': ('same_order', '--same-order'),
        }
        
        if key.upper() in evasion_map:
            name, cmd = evasion_map[key.upper()]
            if self.flags.get(name):
                self.flags[name] = False
            else:
                self.flags[name] = True
        
        self.loop.widget.body = self.create_evasion_menu()


def main():
    print('\n' + '='*60)
    print('  NMAP EXPLOIT GUI v2.0 - Interactive Scanner')
    print('  Requires: urwid (pip install urwid)')
    print('='*60 + '\n')
    
    try:
        import urwid
    except ImportError:
        print("[-] Error: urwid not installed!")
        print("[+] Install with: pip install urwid")
        sys.exit(1)
    
    gui = NmapGUI()
    
    parser = __import__('argparse').ArgumentParser(description='Nmap GUI Tool')
    parser.add_argument('-t', '--target', help='Target IP/hostname')
    parser.add_argument('-p', '--port', help='Ports to scan')
    parser.add_argument('--batch', action='store_true', help='Batch mode with args')
    
    args = parser.parse_args()
    
    if args.batch and args.target:
        gui.settings['target'] = args.target
        if args.port:
            gui.settings['port'] = args.port
        
        cmd = gui.build_command()
        result = subprocess.run(cmd, capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
    else:
        gui.run()


if __name__ == '__main__':
    main()
