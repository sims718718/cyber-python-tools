# pcap-analyzer

Parses a packet capture (`.pcap`) file and prints a summary table of the traffic it contains.

## What it does

The `pcap_analyzer.py` tool reads a `.pcap` file with [pypcapfile](https://pypi.org/project/pypcapfile/) and, for each packet, resolves:

- **MAC OUI/vendor** (source and destination), via a bundled `oui.pickle` lookup table
- **Transport protocol name** (TCP/UDP/ICMP/etc.), via a bundled `protocol.pickle` lookup table
- **Port name** (source and destination), via a bundled `ports.pickle` lookup table

It handles four kinds of frames:

- **IPv4 + TCP**: source/destination IP, MAC, vendor, port, and port name
- **IPv4 + UDP**: same as TCP
- **IPv4 + ICMP**: ICMP type/code in place of ports
- **ARP**: sender/target MAC addresses parsed directly from the ARP header

Results are printed as a `prettytable` summary with one row per packet:
`SRC-IP, DST-IP, PROTOCOL, SRC-MAC, DST-MAC, SRC-MFG, DST-MFG, SRC-PORT, SRC-PORT-NAME, DST-PORT, DST-PORT-NAME, TTL, ICMP-Code, ICMP-Type`.

Frames that are neither IPv4 nor ARP (e.g. IPv6) are skipped.

![Sample port observations output](SamplePortObservations.jpg)

## How to run

```bash
python pcap_analyzer.py
```

The script prompts for a pcap path:

```
Target PCAP File: MODBUS-TestDataPart1.pcap
```

Enter a path to any of the sample captures bundled in this directory, or your own `.pcap` file. An invalid path re-prompts; a file that isn't a readable pcap re-prompts as well.

## Sample data

Three trimmed sample captures are bundled for convenience:

- `MODBUS-TestDataPart1.pcap` — MODBUS/TCP traffic
- `MODBUS-TestDataPart2.pcap` — MODBUS/TCP traffic
- `BACnet_Host.pcap` — BACnet-over-UDP traffic

**Note:** all three bundled captures contain only IPv4 traffic (TCP/UDP) — none of them contain ARP frames. The ARP-parsing code path is implemented and fixed (see below), but it is not exercised by these particular samples. If you run the tool against a capture that does contain ARP traffic, the `SRC-MAC`/`DST-MAC` columns for those rows will show properly formatted `aa:bb:cc:dd:ee:ff`-style addresses.

## Dependencies

- [`pypcapfile`](https://pypi.org/project/pypcapfile/) — pcap file parsing
- [`prettytable`](https://pypi.org/project/prettytable/) — result table formatting

Install via:

```bash
pip install pypcapfile prettytable
```

**Note:** `pypcapfile` 0.12.0 (the latest release on PyPI) imports the standard-library `imp` module, which was removed in Python 3.12. If you're on Python 3.12+, either run this tool under an older interpreter (3.9–3.11) or install a fixed/forked build of `pypcapfile`.

## Bundled lookup tables

`oui.pickle`, `ports.pickle`, and `protocol.pickle` are trusted lookup tables bundled with this tool (carried over unmodified from the original coursework), not data loaded from an untrusted or external source. They're loaded relative to the script's own directory, so the tool works correctly regardless of the current working directory it's run from.

## Author

Raven Sims
