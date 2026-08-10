"""
Packet Sniffer tool that captures and analyzes live network traffic.

Uses Scapy to sniff TCP and DNS packets, extracting and displaying
packet details including source/destination IPs, ports, flags, and timing information.

Author: Raven Sims
"""

from scapy.all import *
from scapy.layers.inet import TCP
from scapy.layers.dns import DNS


count = 0


def pktPrint(pkt):
    """Print details of TCP and DNS packets."""
    if IP in pkt and pkt.haslayer(TCP):
        global count
        print('[+] Detected a TCP Packet')
        timeOfPkt = pkt.time
        sourcePort = pkt.sport
        destinationPort = pkt.dport
        sourceAddress = pkt[IP].src
        destinationAddress = pkt[IP].dst
        windowSize = pkt[IP].window
        TOS = pkt[IP].tos
        timeToLive = pkt[IP].ttl
        DF = pkt[IP].flags
        SYN = pkt[IP].flags

        count += 1

        if sourcePort <= 1024:              # Assume server IP is server
            serverIP   = sourceAddress
            clientIP   = destinationAddress
            serverPort = sourcePort
            status = True
        elif destinationPort <= 1024:       # Assume destination IP is server
            serverIP   = destinationAddress
            clientIP   = sourceAddress
            serverPort = destinationPort
            status = True
        elif sourcePort <= destinationPort: # Assume server IP is server
            serverIP   = sourceAddress
            clientIP   = destinationAddress
            serverPort = sourcePort
            status = True
        elif sourcePort > destinationPort:  # Assume distinatin IP is server
            serverIP   = destinationAddress
            clientIP   = sourceAddress
            serverPort = destinationPort
            status = True
        else:                               # Should never get here
            serverIP   = "FILTER"
            clientIP   = "FILTER"
            serverPort = "FILTER"
            status = False

        status, osContent, fingerPrint = ( status, (serverIP, clientIP, serverPort, "TCP"), [SYN, serverIP, TOS, timeToLive, DF, windowSize] )
        print("Time:", timeOfPkt, "Packet Count:", count, osContent, fingerPrint)

    elif IP in pkt and pkt.haslayer(DNS):
        timeOfPkt = pkt.time
        sourcePort = pkt.sport
        destinationPort = pkt.dport
        sourceAddress = pkt[IP].src
        destinationAddress = pkt[IP].dst
        count += 1
        print('[+] Detected a DNS Packet')
        if sourcePort <= 1024:              # Assume server IP is server
            serverIP   = sourceAddress
            clientIP   = destinationAddress
            serverPort = sourcePort
            status = True
        elif destinationPort <= 1024:       # Assume destination IP is server
            serverIP   = destinationAddress
            clientIP   = sourceAddress
            serverPort = destinationPort
            status = True
        elif sourcePort <= destinationPort: # Assume server IP is server
            serverIP   = sourceAddress
            clientIP   = destinationAddress
            serverPort = sourcePort
            status = True
        elif sourcePort > destinationPort:  # Assume distinatin IP is server
            serverIP   = destinationAddress
            clientIP   = sourceAddress
            serverPort = destinationPort
            status = True
        else:                               # Should never get here
            serverIP   = "FILTER"
            clientIP   = "FILTER"
            serverPort = "FILTER"
            status = False

        status, osContent, fingerPrint = ( status, (serverIP, clientIP, serverPort, "UDP"), ["FILTER","FILTER","FILTER","FILTER","FILTER","FILTER"] )
        print("Time:", timeOfPkt, "Packet Count:", count, osContent, fingerPrint)


if __name__ == '__main__':
    print("Format:", "Time", "Packet Count", "ServerIP -> Client IP", "Port", "Protocol", "PacketInfo")
    interface = get_working_if()
    conf.iface = interface

    # Initialize p before try block to prevent NameError if KeyboardInterrupt
    # occurs before sniff() completes (the typical way to stop this tool)
    p = []

    try:
        p = sniff(prn=pktPrint)

    except KeyboardInterrupt:
        print("Interrupted")
        print("Total Packets captured:", len(p))

    finally:
        print("script end")
        print("Total Packets captured:", len(p))
