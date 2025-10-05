#!/usr/bin/env python3
"""
Advanced Network Scanner
A professional tool for network discovery and port scanning with multi-threading support.
"""

import socket
import ipaddress
import argparse
import concurrent.futures
from datetime import datetime
import json
import sys

class NetworkScanner:
    """Professional network scanner with port scanning capabilities."""
    
    def __init__(self, timeout=1, max_workers=100):
        self.timeout = timeout
        self.max_workers = max_workers
        self.results = []
    
    def scan_port(self, ip, port):
        """Scan a single port on a given IP address."""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((str(ip), port))
            sock.close()
            return result == 0
        except Exception:
            return False
    
    def scan_host(self, ip, ports):
        """Scan multiple ports on a single host."""
        open_ports = []
        hostname = "Unknown"
        
        # Try to resolve hostname
        try:
            hostname = socket.gethostbyaddr(str(ip))[0]
        except socket.herror:
            pass
        
        # Scan ports
        for port in ports:
            if self.scan_port(ip, port):
                open_ports.append(port)
        
        if open_ports:
            result = {
                'ip': str(ip),
                'hostname': hostname,
                'open_ports': open_ports,
                'timestamp': datetime.now().isoformat()
            }
            self.results.append(result)
            return result
        return None
    
    def scan_network(self, network, ports):
        """Scan an entire network range."""
        print(f"[*] Starting network scan on {network}")
        print(f"[*] Scanning ports: {ports}")
        print(f"[*] Timeout: {self.timeout}s | Workers: {self.max_workers}")
        print("-" * 60)
        
        try:
            net = ipaddress.ip_network(network, strict=False)
        except ValueError as e:
            print(f"[!] Invalid network: {e}")
            return []
        
        hosts = list(net.hosts()) if net.num_addresses > 2 else [net.network_address]
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {executor.submit(self.scan_host, ip, ports): ip for ip in hosts}
            
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    print(f"[+] Host found: {result['ip']} ({result['hostname']})")
                    print(f"    Open ports: {', '.join(map(str, result['open_ports']))}")
        
        return self.results
    
    def export_results(self, filename='scan_results.json'):
        """Export scan results to JSON file."""
        with open(filename, 'w') as f:
            json.dump({
                'scan_time': datetime.now().isoformat(),
                'total_hosts': len(self.results),
                'results': self.results
            }, f, indent=2)
        print(f"\n[*] Results exported to {filename}")


def main():
    parser = argparse.ArgumentParser(
        description='Advanced Network Scanner - Professional network discovery tool',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s -n 192.168.1.0/24 -p 22,80,443
  %(prog)s -n 10.0.0.0/24 -p 1-1024 -t 2 -w 50
  %(prog)s -n 192.168.1.1 -p 80,443,8080 -o results.json
        """
    )
    
    parser.add_argument('-n', '--network', required=True,
                        help='Network to scan (e.g., 192.168.1.0/24 or 192.168.1.1)')
    parser.add_argument('-p', '--ports', required=True,
                        help='Ports to scan (e.g., 22,80,443 or 1-1024)')
    parser.add_argument('-t', '--timeout', type=float, default=1.0,
                        help='Socket timeout in seconds (default: 1.0)')
    parser.add_argument('-w', '--workers', type=int, default=100,
                        help='Number of concurrent workers (default: 100)')
    parser.add_argument('-o', '--output', default='scan_results.json',
                        help='Output file for results (default: scan_results.json)')
    
    args = parser.parse_args()
    
    # Parse ports
    ports = []
    try:
        for part in args.ports.split(','):
            if '-' in part:
                start, end = map(int, part.split('-'))
                ports.extend(range(start, end + 1))
            else:
                ports.append(int(part))
    except ValueError:
        print("[!] Invalid port format. Use: 22,80,443 or 1-1024")
        sys.exit(1)
    
    # Create scanner and run
    scanner = NetworkScanner(timeout=args.timeout, max_workers=args.workers)
    
    try:
        start_time = datetime.now()
        results = scanner.scan_network(args.network, ports)
        end_time = datetime.now()
        
        print("\n" + "=" * 60)
        print(f"[*] Scan completed in {(end_time - start_time).total_seconds():.2f} seconds")
        print(f"[*] Total hosts found: {len(results)}")
        
        if results:
            scanner.export_results(args.output)
        else:
            print("[!] No hosts with open ports found")
            
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user")
        sys.exit(0)


if __name__ == '__main__':
    main()
