# packet-sniffer

A live network packet sniffer that captures and analyzes TCP and DNS traffic.

## What it does

Uses Scapy to sniff packets on the active network interface and display detailed information for TCP and DNS packets, including:
- Packet timestamp
- Source and destination IP addresses
- Source and destination ports
- Protocol type (TCP/UDP)
- TCP flags, window size, Time-To-Live (TTL), Differentiated Services Code Point (DSCP/TOS)
- Running packet count

## Usage

```bash
python packet_sniffer.py
```

Press **Ctrl+C** to stop capturing packets. The tool will display the total number of captured packets before exiting.

## Requirements

### System Requirements

This tool requires **elevated privileges (administrator on Windows, root on Linux/macOS)** and a **live network interface** to capture packets.

- **Windows**: Requires Npcap (or WinPcap) to be installed for packet capture capability
- **Linux/macOS**: Requires root/sudo privileges

### Python Dependencies

- `scapy`: For packet capture and parsing

Install via:
```bash
pip install scapy
```

On Windows, Npcap must be installed separately (available at https://npcap.com/).

## Limitations

This tool requires a live network interface and administrative privileges to function, making it unsuitable for:
- Sandboxed or containerized environments
- Headless CI/CD pipelines
- Environments without network access
- Non-administrator user contexts

**Note:** Live packet capture behavior could not be exercised in the development environment and was verified by code inspection only. Automated testing for this tool is limited to static syntax checks (py_compile) due to these system requirements.

## Author

Raven Sims
