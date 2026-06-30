from scapy.all import sniff

def process_packet(packet):
    print("=" * 50)

    if packet.haslayer("IP"):
        print(f"Source IP      : {packet['IP'].src}")
        print(f"Destination IP : {packet['IP'].dst}")
        print(f"Protocol       : {packet['IP'].proto}")

    print(packet.summary())

print("Starting Network Sniffer...")
print("Capturing 10 packets...\n")

sniff(prn=process_packet, count=10)

print("\nPacket capture completed.")