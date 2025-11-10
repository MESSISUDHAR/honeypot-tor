"""
Fetch Tor Nodes from Onionoo API
BEGINNER NOTE: This script fetches Tor relay node data from the Tor Project's Onionoo API
and saves it to data/tor_nodes.json. Run with: python scripts/fetch_tor_nodes.py
"""

import requests
import json
import os
import yaml
from datetime import datetime

# Load configuration
config_path = os.path.join(os.path.dirname(__file__), "..", "backend", "config.yml")
with open(config_path, 'r') as f:
    config = yaml.safe_load(f)

def fetch_tor_nodes():
    """
    Fetch Tor nodes from Onionoo API
    Returns a list of Tor relay nodes with their details
    """
    url = config.get("onionoo_url", "https://onionoo.torproject.org/details")
    
    print("Fetching Tor nodes from Onionoo API...")
    
    try:
        # Fetch relay details
        response = requests.get(url, params={"type": "relay", "running": "true"}, timeout=30)
        response.raise_for_status()
        
        data = response.json()
        relays = data.get("relays", [])
        
        # Extract relevant information
        nodes = []
        for relay in relays:
            # Get IP addresses (prefer IPv4)
            addresses = relay.get("a", [])
            if not addresses:
                continue
            
            ip = addresses[0] if isinstance(addresses[0], str) else addresses[0][0]
            
            node = {
                "fingerprint": relay.get("f", ""),
                "nickname": relay.get("n", ""),
                "ip": ip,
                "or_port": relay.get("or", 0),
                "dir_port": relay.get("dir", 0),
                "flags": relay.get("f", []),
                "country": relay.get("c", "??"),
                "bandwidth": relay.get("b", 0),
                "uptime": relay.get("u", 0),
                "last_seen": relay.get("ls", ""),
            }
            nodes.append(node)
        
        print(f"Fetched {len(nodes)} Tor nodes")
        return nodes
        
    except Exception as e:
        print(f"Error fetching Tor nodes: {e}")
        # Return demo nodes if API fails
        return get_demo_nodes()

def get_demo_nodes():
    """
    Return demo nodes if API is unavailable
    BEGINNER NOTE: These are example Tor nodes for demonstration purposes
    """
    return [
        {
            "fingerprint": "A1B2C3D4E5F6G7H8I9J0K1L2M3N4O5P6Q7R8S9T0",
            "nickname": "DemoEntry",
            "ip": "185.220.100.240",
            "or_port": 443,
            "dir_port": 80,
            "flags": ["Fast", "Stable", "Valid"],
            "country": "DE",
            "bandwidth": 1000000,
            "uptime": 86400,
            "last_seen": datetime.now().isoformat(),
        },
        {
            "fingerprint": "B2C3D4E5F6G7H8I9J0K1L2M3N4O5P6Q7R8S9T0U1",
            "nickname": "DemoMiddle",
            "ip": "185.220.101.1",
            "or_port": 443,
            "dir_port": 80,
            "flags": ["Fast", "Stable"],
            "country": "US",
            "bandwidth": 2000000,
            "uptime": 172800,
            "last_seen": datetime.now().isoformat(),
        },
        {
            "fingerprint": "C3D4E5F6G7H8I9J0K1L2M3N4O5P6Q7R8S9T0U1V2",
            "nickname": "DemoExit",
            "ip": "45.33.2.1",
            "or_port": 443,
            "dir_port": 80,
            "flags": ["Fast", "Stable", "Exit"],
            "country": "NL",
            "bandwidth": 1500000,
            "uptime": 259200,
            "last_seen": datetime.now().isoformat(),
        },
    ]

def save_nodes(nodes, filepath):
    """Save nodes to JSON file"""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    with open(filepath, 'w') as f:
        json.dump(nodes, f, indent=2)
    
    print(f"Saved {len(nodes)} nodes to {filepath}")

def load_tor_nodes():
    """
    Load Tor nodes from JSON file
    BEGINNER NOTE: This function is used by other scripts to load the node data
    """
    filepath = config.get("tor_nodes_path", "data/tor_nodes.json")
    
    if not os.path.exists(filepath):
        print(f"Node file not found at {filepath}. Fetching nodes...")
        nodes = fetch_tor_nodes()
        save_nodes(nodes, filepath)
        return nodes
    
    with open(filepath, 'r') as f:
        return json.load(f)

if __name__ == "__main__":
    # Fetch and save nodes
    nodes = fetch_tor_nodes()
    filepath = config.get("tor_nodes_path", "data/tor_nodes.json")
    save_nodes(nodes, filepath)
    print("Done!")


