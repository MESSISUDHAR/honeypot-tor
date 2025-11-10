"""
PCAP Parser using Scapy
BEGINNER NOTE: This script parses PCAP files and extracts flow information.
Run with: python scripts/parse_pcap.py demo/sample.pcap
"""

import os
import sys
from datetime import datetime
from collections import defaultdict

try:
    from scapy.all import rdpcap, IP, TCP, UDP
    SCAPY_AVAILABLE = True
except ImportError:
    SCAPY_AVAILABLE = False
    print("Warning: Scapy not available. Using demo data.")

def parse_pcap_file(pcap_path):
    """
    Parse PCAP file and extract flows
    BEGINNER NOTE: A flow is a connection between two IP addresses (source and destination)
    Returns a list of flows with timing and packet size information
    """
    if not os.path.exists(pcap_path):
        print(f"PCAP file not found: {pcap_path}. Using demo data.")
        return get_demo_flows()
    
    if not SCAPY_AVAILABLE:
        return get_demo_flows()
    
    try:
        packets = rdpcap(pcap_path)
        flows = extract_flows(packets)
        return flows
    except Exception as e:
        print(f"Error parsing PCAP: {e}. Using demo data.")
        return get_demo_flows()

def extract_flows(packets):
    """
    Extract flows from packets
    BEGINNER NOTE: Groups packets by source/destination IP and port to create flows
    """
    flows = defaultdict(lambda: {
        'packets': [],
        'start_time': None,
        'end_time': None,
        'total_bytes': 0
    })
    
    for packet in packets:
        if not packet.haslayer(IP):
            continue
        
        ip_layer = packet[IP]
        src_ip = ip_layer.src
        dst_ip = ip_layer.dst
        
        # Get protocol layer
        if packet.haslayer(TCP):
            protocol = 'TCP'
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport
        elif packet.haslayer(UDP):
            protocol = 'UDP'
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport
        else:
            continue
        
        # Create flow key (bidirectional)
        flow_key = tuple(sorted([(src_ip, src_port), (dst_ip, dst_port)]))
        
        # Get packet timestamp
        timestamp = float(packet.time)
        
        # Get packet size
        packet_size = len(packet)
        
        # Update flow
        flow = flows[flow_key]
        flow['packets'].append({
            'timestamp': timestamp,
            'size': packet_size,
            'src_ip': src_ip,
            'dst_ip': dst_ip,
            'src_port': src_port,
            'dst_port': dst_port,
        })
        
        if flow['start_time'] is None or timestamp < flow['start_time']:
            flow['start_time'] = timestamp
        if flow['end_time'] is None or timestamp > flow['end_time']:
            flow['end_time'] = timestamp
        
        flow['total_bytes'] += packet_size
    
    # Convert to list format
    result = []
    for flow_key, flow_data in flows.items():
        if len(flow_data['packets']) == 0:
            continue
        
        # Calculate statistics
        packet_sizes = [p['size'] for p in flow_data['packets']]
        mean_size = sum(packet_sizes) / len(packet_sizes)
        std_size = (sum((x - mean_size) ** 2 for x in packet_sizes) / len(packet_sizes)) ** 0.5
        
        result.append({
            'src_ip': flow_data['packets'][0]['src_ip'],
            'dst_ip': flow_data['packets'][0]['dst_ip'],
            'src_port': flow_data['packets'][0]['src_port'],
            'dst_port': flow_data['packets'][0]['dst_port'],
            'start_time': flow_data['start_time'],
            'end_time': flow_data['end_time'],
            'duration': flow_data['end_time'] - flow_data['start_time'],
            'num_packets': len(flow_data['packets']),
            'total_bytes': flow_data['total_bytes'],
            'mean_packet_size': mean_size,
            'std_packet_size': std_size,
            'packets': flow_data['packets'],
        })
    
    return result

def get_demo_flows():
    """
    Return demo flows for testing
    BEGINNER NOTE: These are example network flows for demonstration
    """
    base_time = datetime.now().timestamp()
    
    return [
        {
            'src_ip': '103.11.44.67',
            'dst_ip': '185.220.100.240',  # Entry node
            'src_port': 54321,
            'dst_port': 443,
            'start_time': base_time,
            'end_time': base_time + 2.5,
            'duration': 2.5,
            'num_packets': 15,
            'total_bytes': 12000,
            'mean_packet_size': 800,
            'std_packet_size': 150,
            'packets': [
                {'timestamp': base_time + i * 0.2, 'size': 800 + i * 10, 'src_ip': '103.11.44.67', 'dst_ip': '185.220.100.240', 'src_port': 54321, 'dst_port': 443}
                for i in range(15)
            ],
        },
        {
            'src_ip': '185.220.100.240',  # Entry node
            'dst_ip': '185.220.101.1',  # Middle node
            'src_port': 443,
            'dst_port': 443,
            'start_time': base_time + 3.0,
            'end_time': base_time + 5.5,
            'duration': 2.5,
            'num_packets': 12,
            'total_bytes': 9600,
            'mean_packet_size': 800,
            'std_packet_size': 120,
            'packets': [
                {'timestamp': base_time + 3.0 + i * 0.2, 'size': 780 + i * 8, 'src_ip': '185.220.100.240', 'dst_ip': '185.220.101.1', 'src_port': 443, 'dst_port': 443}
                for i in range(12)
            ],
        },
        {
            'src_ip': '185.220.101.1',  # Middle node
            'dst_ip': '45.33.2.1',  # Exit node
            'src_port': 443,
            'dst_port': 443,
            'start_time': base_time + 6.0,
            'end_time': base_time + 8.5,
            'duration': 2.5,
            'num_packets': 10,
            'total_bytes': 8000,
            'mean_packet_size': 800,
            'std_packet_size': 100,
            'packets': [
                {'timestamp': base_time + 6.0 + i * 0.25, 'size': 750 + i * 10, 'src_ip': '185.220.101.1', 'dst_ip': '45.33.2.1', 'src_port': 443, 'dst_port': 443}
                for i in range(10)
            ],
        },
        {
            'src_ip': '45.33.2.1',  # Exit node
            'dst_ip': '192.168.1.100',  # Honeypot target
            'src_port': 443,
            'dst_port': 80,
            'start_time': base_time + 9.0,
            'end_time': base_time + 11.5,
            'duration': 2.5,
            'num_packets': 18,
            'total_bytes': 14400,
            'mean_packet_size': 800,
            'std_packet_size': 180,
            'packets': [
                {'timestamp': base_time + 9.0 + i * 0.15, 'size': 820 + i * 5, 'src_ip': '45.33.2.1', 'dst_ip': '192.168.1.100', 'src_port': 443, 'dst_port': 80}
                for i in range(18)
            ],
        },
    ]

if __name__ == "__main__":
    # Parse command line argument
    if len(sys.argv) > 1:
        pcap_path = sys.argv[1]
    else:
        pcap_path = "demo/sample.pcap"
    
    flows = parse_pcap_file(pcap_path)
    
    print(f"Parsed {len(flows)} flows from {pcap_path}")
    for i, flow in enumerate(flows):
        print(f"Flow {i+1}: {flow['src_ip']}:{flow['src_port']} -> {flow['dst_ip']}:{flow['dst_port']}")
        print(f"  Duration: {flow['duration']:.2f}s, Packets: {flow['num_packets']}, Bytes: {flow['total_bytes']}")


