# Advanced Network Scanner

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg) ![License](https://img.shields.io/badge/License-MIT-green.svg) ![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20macOS-lightgrey.svg)

A professional, multi-threaded network scanner for network discovery and port scanning operations. Perfect for IT administrators, security professionals, and network engineers.

## Features

- **Fast Multi-threaded Scanning**: Concurrent scanning with configurable worker threads
- **Flexible Port Specification**: Support for individual ports, ranges, and combinations
- **Hostname Resolution**: Automatic DNS reverse lookup for discovered hosts
- **JSON Export**: Export results in structured JSON format for further analysis
- **Configurable Timeouts**: Adjust scan speed vs accuracy with custom timeouts
- **Professional Output**: Clean, formatted console output with progress indicators

## Installation

```bash
# Clone the repository
git clone https://github.com/x0VIER/python-network-scanner.git
cd python-network-scanner

# No additional dependencies required - uses Python standard library only!
```

## Usage

### Basic Scan

```bash
# Scan a single host
python3 network_scanner.py -n 192.168.1.1 -p 22,80,443

# Scan a subnet
python3 network_scanner.py -n 192.168.1.0/24 -p 22,80,443
```

### Advanced Scanning

```bash
# Scan port range with custom timeout
python3 network_scanner.py -n 10.0.0.0/24 -p 1-1024 -t 2 -w 50

# Fast scan with more workers
python3 network_scanner.py -n 192.168.1.0/24 -p 80,443,8080 -w 200

# Export results to custom file
python3 network_scanner.py -n 192.168.1.0/24 -p 22,80,443 -o my_scan.json
```

### Command Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `-n, --network` | Network to scan (CIDR or single IP) | Required |
| `-p, --ports` | Ports to scan (comma-separated or range) | Required |
| `-t, --timeout` | Socket timeout in seconds | 1.0 |
| `-w, --workers` | Number of concurrent workers | 100 |
| `-o, --output` | Output JSON file | scan_results.json |

## Output Format

The scanner generates JSON output with the following structure:

```json
{
  "scan_time": "2025-10-04T21:30:00.123456",
  "total_hosts": 3,
  "results": [
    {
      "ip": "192.168.1.1",
      "hostname": "router.local",
      "open_ports": [22, 80, 443],
      "timestamp": "2025-10-04T21:30:05.123456"
    }
  ]
}
```

## Use Cases

- **Network Discovery**: Identify active hosts on your network
- **Security Auditing**: Find open ports and potential vulnerabilities
- **Infrastructure Monitoring**: Track changes in network topology
- **Compliance Checking**: Verify firewall rules and port configurations
- **Troubleshooting**: Diagnose connectivity issues

## Performance Tips

- **Large Networks**: Reduce workers (`-w 50`) and increase timeout (`-t 2`) for stability
- **Fast Scans**: Increase workers (`-w 200`) for speed on reliable networks
- **Accuracy**: Use longer timeouts (`-t 3`) for slow or distant networks

## Requirements

- Python 3.7 or higher
- No external dependencies (uses standard library only)
- Network access to target hosts

## Security Notice

This tool is intended for legitimate network administration and security testing purposes only. Always ensure you have proper authorization before scanning networks you don't own or manage.

## Contributing

Contributions are welcome! Please feel free to submit pull requests, report bugs, or suggest new features.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

Created by x0VIER - IT Automation & Security Tools

## Roadmap

- [ ] Add service detection for open ports
- [ ] Implement OS fingerprinting
- [ ] Add support for UDP scanning
- [ ] Create web-based dashboard for results
- [ ] Add integration with vulnerability databases
