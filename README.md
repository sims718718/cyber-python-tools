# Security Toolkit

A curated collection of security and forensics tools for educational and practical use. This toolkit comprises practical implementations of common cybersecurity tasks including packet analysis, cryptography, steganography, malware analysis, and anomaly detection. Originally developed as coursework for CYBV 473 (Practical Skills in Cybersecurity) at the University of Arizona, these tools have been polished and organized for wider use.

## Tools

| Name | Description | Run Command |
|------|-------------|-------------|
| *To be populated as tools are added* | | |

## Setup

### Requirements

- Python 3.6 or higher
- Dependencies (install via `pip install -r requirements.txt`)

### Installation

```bash
pip install -r requirements.txt
```

### Special Considerations

- **Scapy-based tools** (`packet-sniffer`, `tcp-client-server`, `pcap-analyzer`): These require administrative/root privileges and Npcap on Windows.
- **VirusTotal Client**: Requires a `VT_API_KEY` environment variable set with your VirusTotal API key.

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

## Author

Raven Sims
