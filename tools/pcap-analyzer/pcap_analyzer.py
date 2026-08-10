"""
PCAP Analyzer tool that parses a packet capture file and summarizes traffic.

Reads a .pcap file with pypcapfile, resolves MAC OUI/vendor, transport
protocol, and port names via bundled lookup tables, and prints a
PrettyTable summary of IPv4/TCP/UDP/ICMP/ARP traffic found in the capture.

Author: Raven Sims
"""

import os                # Operating/Filesystem Module
import pickle            # Object serialization
import time              # Basic Time Module
import re                # regular expression library
from binascii import unhexlify
import struct
import ctypes

from prettytable import PrettyTable   # pip install prettytable

# Requires pypcapfile: pip install pypcapfile
from pcapfile import savefile
from pcapfile.protocols.linklayer import ethernet
from pcapfile.protocols.network   import ip
from pcapfile.protocols.transport import tcp
from pcapfile.protocols.transport import udp


class ETH:
    '''LOOKUP ETH TYPE'''
    def __init__(self):

        self.ethTypes = {}

        self.ethTypes[2048]   = "IPv4"
        self.ethTypes[2054]   = "ARP"
        self.ethTypes[34525]  = "IPv6"

    def lookup(self, ethType):

        try:
            result = self.ethTypes[ethType]
        except:
            result = "not-supported"

        return result

# MAC Address Lookup Class
class MAC:
    ''' OUI TRANSLATION MAC TO MFG'''
    def __init__(self):

        # Open the MAC Address OUI Dictionary
        # oui.pickle is a trusted lookup table bundled with this tool
        # (not data from an untrusted/external source).
        ouiPath = os.path.join(os.path.dirname(__file__), 'oui.pickle')
        with open(ouiPath, 'rb') as pickleFile:
            self.macDict = pickle.load(pickleFile)

    def lookup(self, macAddress):
        try:
            result = self.macDict[macAddress]
            cc  = result[0]
            oui = result[1]
            return cc+","+oui
        except:
            return "Unknown"

# Transport Lookup Class

class TRANSPORT:
    ''' PROTOCOL TO NAME LOOKUP'''
    def __init__(self):

        # Open the transport protocol Address OUI Dictionary
        # protocol.pickle is a trusted lookup table bundled with this tool
        # (not data from an untrusted/external source).
        protocolPath = os.path.join(os.path.dirname(__file__), 'protocol.pickle')
        with open(protocolPath, 'rb') as pickleFile:
            self.proDict = pickle.load(pickleFile)
    def lookup(self, protocol):
        try:
            result = self.proDict[protocol]
            return result
        except:
            return ["unknown", "unknown", "unknown"]

#PORTS Lookup Class

class PORTS:
    ''' PORT NUMBER TO PORT NAME LOOKUP'''
    def __init__(self):

        # Open the Port Number Lookup Dictionary
        # ports.pickle is a trusted lookup table bundled with this tool
        # (not data from an untrusted/external source).
        portsPath = os.path.join(os.path.dirname(__file__), 'ports.pickle')
        with open(portsPath, 'rb') as pickleFile:
            self.portDict = pickle.load(pickleFile)

    def lookup(self, port, portType):
        try:
            result = self.portDict[(port,portType)]
            return result
        except:
            return "EPH"

class ICMP(ctypes.Structure):
    """
    Represents a TCP packet
    """

    _fields_ = [('type', ctypes.c_uint),   # source port
                ('code', ctypes.c_uint),   # destination port
                ('checksum', ctypes.c_ushort),       # sequence number
                ('message body', ctypes.c_ushort),       # acknowledgment number
                ]
    icmpHeaderSize = 8

    def __init__(self, packet):
        super(ICMP, self).__init__()
        fields = struct.unpack('<BBHHH', packet[:self.icmpHeaderSize])
        self.type = fields[0]
        self.code = fields[1]
        self.sum = fields[2]
        self.id = fields[3]
        self.payload = packet[self.icmpHeaderSize:]

class ARP(ctypes.Structure):
    """
    Represents an ARP packet.

    packet[:28] holds the fixed-size Ethernet/IPv4 ARP payload:
    hwtype(2s) prototype(2s) hwsize(1s) protosize(1s) opcode(2s)
    sender-MAC(6s) sender-IP(4s) target-MAC(6s) target-IP(4s) = 28 bytes.
    """

    _fields_ = [('dst-MAC', ctypes.c_uint),   # source port
                ('Src-MAC', ctypes.c_uint),   # destination port
                ('TYP', ctypes.c_ushort),       # sequence number
                ('Request-Reply', ctypes.c_ushort),       # acknowledgment number
                ('PAD', ctypes.c_ushort),
                ('CRC', ctypes.c_ushort)]

    icmpHeaderSize = 28

    def __init__(self, packet, offset):
        super(ARP, self).__init__()
        fields = struct.unpack('2s2s1s1s2s6s4s6s4s', packet[:self.icmpHeaderSize])
        self.hwtype = fields[0]
        self.prototype = fields[1]
        self.hwsize = fields[2]
        self.protosize = fields[3]
        self.opcode = fields[4]
        self.src_mac = fields[5]
        self.src_ip = fields[6]
        self.dst_mac = fields[7]
        self.dst_ip = fields[8]


if __name__ == '__main__':

        # Create Lookup Objects
        macOBJ  = MAC()
        traOBJ  = TRANSPORT()
        portOBJ = PORTS()
        ethOBJ  = ETH()

        # creating a table
        resultTable = PrettyTable(["SRC-IP","DST-IP","PROTOCOL","SRC-MAC","DST-MAC","SRC-MFG","DST-MFG","SRC-PORT","SRC-PORT-NAME","DST-PORT","DST-PORT-NAME","TTL","ICMP-Code","ICMP-Type"])
        ''' Attemp to open a PCAP '''
        while True:
            targetPCAP = input("Target PCAP File: ")
            if not os.path.isfile(targetPCAP):
                print("Invalid File: Please enter valid path\n")
                continue
            try:
                pcapCapture = open(targetPCAP, 'rb')
                capture = savefile.load_savefile(pcapCapture, layers=0, verbose=False)
                print("PCAP Ready for Processing")
                break
            except:
                # Unable to ingest pcap
                print("!! Unsupported PCAP File Format !! ")
                continue

        totPackets      = 0
        pktCnt          = 0

        # Now process each packet
        for pkt in capture.packets:
            pktCnt += 1

            # Reset per-packet fields so an under-populated branch (e.g. ARP,
            # which doesn't set ports/ttl, or ICMP, which doesn't set ports)
            # can't leave a NameError or stale values from the previous packet.
            srcIP = dstIP = transport = ttl = srcPort = dstPort = srcPortName = dstPortName = icmpType = icmpCode = ""

            # extract the hour the packet was captured
            timeStruct  = time.gmtime(pkt.timestamp)
            capHour     = timeStruct.tm_hour - 1

            # Get the raw ethernet frame
            ethFrame = ethernet.Ethernet(pkt.raw())

            '''
            Ethernet Header
            0                   1                   2                   3                   4
            0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7
            +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
            |                                      Destination Address                                      |
            +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
            |                                         Source Address                                        |
            +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
            |           EtherType           |                                                               |
            +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+                                                               +
            |                                                                                               |
            +                                            Payload                                            +
            |                                                                                               |
            +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+

            '''

            ''' ---- Extract the source mac address ---- '''
            # pcapfile's Ethernet class already returns src/dst as
            # colon-separated hex ASCII bytes (e.g. b'aa:bb:cc:dd:ee:ff'),
            # so mapping each byte back through chr() reconstructs the
            # original hex-colon string as-is.
            srcMAC          = "".join(map(chr, ethFrame.src))
            srcMACLookup    = srcMAC[0:8].upper()
            # remove the colon seperators
            # note the variable names starting with fld, we will use these later
            srcMACLookup  = re.sub(':','',srcMACLookup)

            # Attempt to lookup the mfg in our lookup table
            # Country Code and Organization
            srcMFG  = macOBJ.lookup(srcMACLookup)

            ''' Extract the destination mac address ---'''
            dstMAC          = "".join(map(chr, ethFrame.dst))
            dstMACLookup    = dstMAC[0:8].upper()
            # remove the colon seperators
            # note the variable names starting with fld, we will use these later
            dstMACLookup  = re.sub(':','',dstMACLookup)

            # Attempt to lookup the mfg in our lookup table
            # Country Code and Organization
            dstMFG = macOBJ.lookup(dstMACLookup)

            ''' Lookup the Frame Type '''
            frameType = ethOBJ.lookup(ethFrame.type)

            ''' Process any IPv4 Frames '''

            if frameType == "IPv4":
                '''
                ipV4 Header
                0                   1                   2                   3
                0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
                +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                |Version|  IHL  |Type of Service|          Total Length         |
                +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                |         Identification        |Flags|     Fragment Offset     |
                +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                |  Time to Live |    Protocol   |        Header Checksum        |
                +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                |                         Source Address                        |
                +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                |                      Destination Address                      |
                +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                |                    Options                    |    Padding    |
                +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                '''

                ''' Extract the payload '''
                ipPacket = ip.IP(unhexlify(ethFrame.payload))
                ttl = ipPacket.ttl

                ''' Extract the source and destination ip addresses '''
                srcIP = "".join(map(chr,ipPacket.src))
                dstIP = "".join(map(chr,ipPacket.dst))

                ''' Extract the protocol in use '''
                protocol = str(ipPacket.p)

                ''' Lookup the transport protocol in use '''
                transport = traOBJ.lookup(protocol)[0]

                '''Grabbing header length for later'''
                hdl = ipPacket.hl

                if transport == "TCP":

                    '''
                    TCP HEADER
                    0                   1                   2                   3
                    0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
                    +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                    |          Source Port          |        Destination Port       |
                    +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                    |                        Sequence Number                        |
                    +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                    |                     Acknowledgment Number                     |
                    +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                    | Offset|  Res. |     Flags     |             Window            |
                    +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                    |            Checksum           |         Urgent Pointer        |
                    +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                    |                    Options                    |    Padding    |
                    +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                    '''

                    tcpPacket = tcp.TCP(unhexlify(ethFrame.payload))

                    #Obtaining port numbers
                    srcPort = tcpPacket.src_port
                    dstPort = tcpPacket.dst_port

                    #Obtaining checksum
                    chkSum = tcpPacket.sum

                    #Look up our port
                    srcPortName = portOBJ.lookup(str(srcPort),"TCP")
                    dstPortName = portOBJ.lookup(str(dstPort),"TCP")
                    icmpType = ""
                    icmpCode = ""

                elif transport == "UDP":
                    '''
                     0                   1                   2                   3
                     0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
                     +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                     |          Source Port          |        Destination Port       |
                     +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                     |             Length            |            Checksum           |
                     +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                     '''
                    udpPacket = udp.UDP(unhexlify(ethFrame.payload))

                    #Obtaining Port information
                    srcPort = udpPacket.src_port
                    dstPort = udpPacket.dst_port

                    #Obtaining checksum
                    udpChkSum = udpPacket.sum

                    #Look up port names
                    srcPortName = portOBJ.lookup(str(srcPort),"UDP")
                    dstPortName = portOBJ.lookup(str(dstPort),"UDP")

                    icmpType = ""
                    icmpCode = ""

                elif transport == "ICMP":

                    '''
                     0                   1                   2                   3
                     0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
                     +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                     |      Type     |      Code     |            Checksum           |
                     +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                     |                                                               |
                     +                          Message Body                         +
                     |                                                               |
                     +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                     '''

                    icmpPacket = ICMP(unhexlify(ethFrame.payload))

                    icmpType = icmpPacket.type
                    icmpCode = icmpPacket.code


            elif frameType == "ARP":
                '''
                0                   1
                0 1 2 3 4 5 6 7 8 9 0 1 2 3
                +-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                |  Dst-MAC  |  Src-MAC  |TYP|
                +-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                |                           |
                +       Request-Reply       +
                |                           |
                +-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                |        PAD        |  CRC  |
                +-+-+-+-+-+-+-+-+-+-+-+-+-+-+
                '''

                arpPacket = ARP(unhexlify(ethFrame.payload), 0)
                # arpPacket.src_mac/dst_mac are raw 6-byte MAC values
                # (struct.unpack '6s' fields), so format them as
                # colon-separated hex, not raw chr()-mapped bytes.
                srcMAC = ':'.join('{:02x}'.format(b) for b in arpPacket.src_mac)
                dstMAC = ':'.join('{:02x}'.format(b) for b in arpPacket.dst_mac)
                icmpType = ""
                icmpCode = ""

            else:
                continue
            #Adding results to our prettytable
            resultTable.add_row([ srcIP,dstIP,transport,srcMAC,dstMAC,srcMFG,dstMFG,srcPort,srcPortName,dstPort,dstPortName,ttl,icmpCode,icmpType])


        print(resultTable)
        print("\n\nScript End")
