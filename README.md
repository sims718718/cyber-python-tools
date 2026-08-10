# Security Toolkit

A curated collection of security and forensics tools for educational and practical use. This toolkit comprises practical implementations of common cybersecurity tasks including packet analysis, cryptography, steganography, malware analysis, and anomaly detection. Originally developed as coursework for CYBV 473 (Practical Skills in Cybersecurity), these tools have been polished and organized for wider use.

## Tools

| Name | Description | Run Command |
|------|-------------|-------------|
| [string-search](tools/string-search/) | Demonstrates basic string analysis (lowercase, char/word counts, sorting, keyword occurrence) on a built-in example. | `python string_search.py` |
| [hash-firewall-log-parser](tools/hash-firewall-log-parser/) | Scans a firewall log for unique worm-related entries; recursively MD5-hashes every file in a directory tree. | `python firewall_log_parser.py` / `python file_hasher.py [directory]` |
| [file-processor](tools/file-processor/) | Walks a directory and prints per-file metadata (size, created/modified time, owner UID, hex header). | `python file_processor.py` |
| [exif-metadata-extractor](tools/exif-metadata-extractor/) | Lists image files with PIL metadata; extracts EXIF GPS/camera data and exports results to CSV. | `python image_search.py` / `python exif_gps_mapper.py` |
| [memdump-extractor](tools/memdump-extractor/) | Extracts email addresses/URLs and printable strings from a binary memory dump via regex. | `python email_url_extractor.py [file]` / `python string_extractor.py` |
| [web-scraper](tools/web-scraper/) | Scrapes a target page's title, links, and images via `requests` + BeautifulSoup. | `python web_scraper.py <url>` |
| [tcp-client-server](tools/tcp-client-server/) | Minimal TCP client/server pair — the server MD5-hashes whatever the client sends and echoes the hash back. | `python server.py` then `python client.py` |
| [packet-sniffer](tools/packet-sniffer/) | Live packet sniffer (Scapy) capturing and printing TCP/DNS traffic details. | `python packet_sniffer.py` |
| [pcap-analyzer](tools/pcap-analyzer/) | Parses a `.pcap` file and prints a summary table (IPv4/TCP/UDP/ICMP/ARP) with MAC vendor/protocol/port name resolution. | `python pcap_analyzer.py` |
| [lsb-steganography](tools/lsb-steganography/) | LSB image steganography demo — hides codebook messages into a BMP's pixel data. | `python lsb_steganography.py` |
| [nltk-transcript-analyzer](tools/nltk-transcript-analyzer/) | Menu-driven NLTK exploration of a text corpus (vocab, concordance, similarity, word index). | `python transcript_analyzer.py` |
| [virustotal-client](tools/virustotal-client/) | Recursively hashes files in a directory and looks up each hash's reputation via the VirusTotal Public API. | `python vt_client.py` |
| [ml-anomaly-detection](tools/ml-anomaly-detection/) | Deterministic anomaly-detection demo on synthetic network-traffic data using scikit-learn's IsolationForest. | `python anomaly_detection.py` |
| [web-scraper-nlp-final](tools/web-scraper-nlp-final/) | Capstone: crawls a site one level deep, extracts titles/images/phone numbers/zip codes/text per page, then runs NLTK analysis across all scraped text. | `python web_scraper_nlp.py <url>` |

## Setup

### Requirements

- Python 3.9–3.11 recommended. All tools work on Python 3.12+ except `pcap-analyzer`, which requires Python < 3.12 (see its README).
- Dependencies (install via `pip install -r requirements.txt`)

### Installation

```bash
pip install -r requirements.txt
```

### Special Considerations

- **Scapy-based tools** (`packet-sniffer`, `pcap-analyzer`): These require administrative/root privileges and Npcap on Windows.
- **Python version requirement**: `pcap-analyzer` requires Python < 3.12 due to an unmaintained dependency (`pypcapfile`), which uses the `imp` module removed in Python 3.12.
- **NLTK data downloads**: `nltk-transcript-analyzer` and `web-scraper-nlp-final` require one-time NLTK data downloads (e.g., `nltk.download('punkt')`) before first use — see each tool's README for the exact list of required downloads.
- **VirusTotal Client**: Requires a `VT_API_KEY` environment variable set with your VirusTotal API key.

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

## Author

Raven Sims
