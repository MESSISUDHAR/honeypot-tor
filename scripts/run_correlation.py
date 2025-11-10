"""
Correlation Engine - Core Timing and Volume Correlation
BEGINNER NOTE: This is the main correlation engine that matches Tor flows with honeypot hits
based on timing and traffic patterns. Run with: python scripts/run_correlation.py
"""

import os
import sys
import json
import yaml
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional

# Add paths for imports
sys.path.append(os.path.dirname(__file__))

from parse_pcap import parse_pcap_file, get_demo_flows
from fetch_tor_nodes import load_tor_nodes
from train_isolation_forest import load_model, predict_anomaly

# Load configuration
config_path = os.path.join(os.path.dirname(__file__), "..", "backend", "config.yml")
with open(config_path, 'r') as f:
    config = yaml.safe_load(f)

def calculate_timing_score(entry_time: float, exit_time: float, estimated_latency: float = 5.0) -> float:
    """
    Calculate timing correlation score
    BEGINNER NOTE: Compares the time difference between entry and exit nodes
    with the estimated Tor latency. Returns a score between 0 and 1.
    """
    time_diff = abs(exit_time - entry_time)
    latency_diff = abs(time_diff - estimated_latency)
    
    # Normalize: perfect match (latency_diff = 0) gives score 1.0
    # Large differences give lower scores
    # Use a window of ±5 seconds
    window = 5.0
    if latency_diff > window:
        return 0.0
    
    # Linear decay within window
    score = 1.0 - (latency_diff / window)
    return max(0.0, min(1.0, score))

def calculate_volume_score(flow1_bytes: int, flow2_bytes: int) -> float:
    """
    Calculate volume similarity score
    BEGINNER NOTE: Compares the byte counts of two flows.
    Similar volumes get higher scores.
    """
    if flow1_bytes == 0 and flow2_bytes == 0:
        return 1.0
    
    if flow1_bytes == 0 or flow2_bytes == 0:
        return 0.0
    
    # Calculate normalized difference
    diff = abs(flow1_bytes - flow2_bytes)
    max_bytes = max(flow1_bytes, flow2_bytes)
    
    # Score decreases as difference increases
    score = 1.0 - (diff / max_bytes)
    return max(0.0, min(1.0, score))

def extract_features(flow: Dict[str, Any]) -> np.ndarray:
    """
    Extract features for ML model
    BEGINNER NOTE: Converts flow data into a feature vector for the ML model.
    Features: [inter_arrival_time, mean_packet_size, std_packet_size, flow_duration, num_packets]
    """
    if flow['num_packets'] > 1:
        inter_arrival = flow['duration'] / flow['num_packets']
    else:
        inter_arrival = flow['duration']
    
    features = np.array([
        inter_arrival,
        flow['mean_packet_size'],
        flow['std_packet_size'],
        flow['duration'],
        flow['num_packets']
    ])
    
    return features

def get_candidate_origins(flows: List[Dict[str, Any]], exit_node_ip: str) -> List[str]:
    """
    Extract candidate origin IPs from flows
    BEGINNER NOTE: Finds IP addresses that could be the origin (not Tor nodes or honeypot)
    """
    # Load Tor nodes to filter them out
    try:
        nodes = load_tor_nodes()
        node_ips = {node['ip'] for node in nodes}
    except:
        node_ips = set()
    
    # Also filter out exit node and honeypot IPs
    honeypot_ips = {'192.168.1.100', '127.0.0.1', 'localhost'}
    filtered_ips = node_ips | honeypot_ips | {exit_node_ip}
    
    # Extract origin candidates
    candidates = set()
    for flow in flows:
        src_ip = flow['src_ip']
        dst_ip = flow['dst_ip']
        
        # If source is not a Tor node or honeypot, it's a candidate
        if src_ip not in filtered_ips:
            candidates.add(src_ip)
        
        # If destination is not a Tor node or honeypot, it's a candidate
        if dst_ip not in filtered_ips:
            candidates.add(dst_ip)
    
    return list(candidates)

def run_correlation_analysis(case_id: str, use_demo_data: bool = True) -> Dict[str, Any]:
    """
    Run complete correlation analysis
    BEGINNER NOTE: This is the main function that orchestrates the correlation process.
    It:
    1. Parses PCAP data (or uses demo data)
    2. Identifies Tor relay nodes
    3. Finds candidate origin IPs
    4. Calculates timing and volume scores
    5. Runs ML anomaly detection
    6. Ranks candidates by confidence
    """
    print(f"Running correlation analysis for case {case_id}...")
    
    # Step 1: Parse PCAP or use demo data
    if use_demo_data:
        flows = get_demo_flows()
        print(f"Using demo data: {len(flows)} flows")
    else:
        pcap_path = config.get("pcap_path", "demo/sample.pcap")
        flows = parse_pcap_file(pcap_path)
        print(f"Parsed PCAP: {len(flows)} flows")
    
    # Step 2: Identify exit node (last node before honeypot)
    # In demo data, exit node is the one connecting to honeypot
    exit_node_ip = None
    honeypot_flow = None
    
    for flow in flows:
        if flow['dst_ip'] in ['192.168.1.100', '127.0.0.1'] or 'honeypot' in flow['dst_ip'].lower():
            exit_node_ip = flow['src_ip']
            honeypot_flow = flow
            break
    
    if not exit_node_ip:
        # Default exit node for demo
        exit_node_ip = "45.33.2.1"
        honeypot_flow = flows[-1] if flows else None
    
    # Step 3: Get exit node details
    nodes = load_tor_nodes()
    exit_node = next((node for node in nodes if node['ip'] == exit_node_ip), None)
    if not exit_node:
        exit_node = {
            "fingerprint": "C3D4E5F6G7H8I9J0K1L2M3N4O5P6Q7R8S9T0U1V2",
            "nickname": "DemoExit",
            "ip": exit_node_ip,
            "country": "NL",
        }
    
    # Step 4: Find entry node (first node in chain)
    entry_node_ip = None
    entry_flow = None
    
    for flow in flows:
        if flow['src_ip'] not in [exit_node_ip] and flow['dst_ip'] not in ['192.168.1.100']:
            # This could be an entry node flow
            # Look for flows where source is a candidate origin
            candidate_origins = get_candidate_origins([flow], exit_node_ip)
            if candidate_origins:
                entry_node_ip = flow['dst_ip']
                entry_flow = flow
                break
    
    if not entry_node_ip:
        # Default entry node for demo
        entry_node_ip = "185.220.100.240"
        entry_flow = flows[0] if flows else None
    
    entry_node = next((node for node in nodes if node['ip'] == entry_node_ip), None)
    if not entry_node:
        entry_node = {
            "fingerprint": "A1B2C3D4E5F6G7H8I9J0K1L2M3N4O5P6Q7R8S9T0",
            "nickname": "DemoEntry",
            "ip": entry_node_ip,
            "country": "DE",
        }
    
    # Step 5: Get candidate origin IPs
    candidate_origins = get_candidate_origins(flows, exit_node_ip)
    
    # If no candidates found, use demo candidates
    if not candidate_origins:
        candidate_origins = ['103.11.44.67', '103.11.44.98', '203.0.113.1']
    
    print(f"Found {len(candidate_origins)} candidate origin IPs")
    
    # Step 6: Calculate scores for each candidate
    candidates = []
    
    # Get weights from config
    weights = config.get('weights', {})
    timing_weight = weights.get('timing', 0.4)
    volume_weight = weights.get('volume', 0.3)
    ml_weight = weights.get('ml_anomaly', 0.3)
    
    # Load ML model
    try:
        model_path = config.get("ml_model_path", "models/model.pkl")
        if os.path.exists(model_path):
            ml_model = load_model(model_path)
            ml_available = True
        else:
            print("Warning: ML model not found. Skipping ML analysis.")
            ml_available = False
            ml_model = None
    except Exception as e:
        print(f"Warning: Could not load ML model: {e}")
        ml_available = False
        ml_model = None
    
    for origin_ip in candidate_origins:
        # Find flows involving this origin IP
        origin_flows = [f for f in flows if origin_ip in [f['src_ip'], f['dst_ip']]]
        
        if not origin_flows:
            continue
        
        # Get entry flow (origin -> entry node)
        entry_flow_candidate = next((f for f in origin_flows if f['dst_ip'] == entry_node_ip), None)
        if not entry_flow_candidate:
            continue
        
        # Calculate timing score
        entry_time = entry_flow_candidate['start_time'] if entry_flow_candidate else None
        exit_time = honeypot_flow['start_time'] if honeypot_flow else None
        
        if entry_time and exit_time:
            estimated_latency = config.get('estimated_tor_latency_min', 3) + \
                              (config.get('estimated_tor_latency_max', 7) - config.get('estimated_tor_latency_min', 3)) / 2
            timing_score = calculate_timing_score(entry_time, exit_time, estimated_latency)
        else:
            timing_score = 0.5  # Default score
        
        # Calculate volume score
        entry_bytes = entry_flow_candidate['total_bytes']
        exit_bytes = honeypot_flow['total_bytes'] if honeypot_flow else entry_bytes
        volume_score = calculate_volume_score(entry_bytes, exit_bytes)
        
        # Calculate ML anomaly score
        ml_suspicious = 0.0
        if ml_available and ml_model:
            try:
                features = extract_features(entry_flow_candidate)
                _, ml_suspicious = predict_anomaly(ml_model, features)
            except Exception as e:
                print(f"Warning: ML prediction failed for {origin_ip}: {e}")
                ml_suspicious = 0.0
        
        # Calculate combined confidence score
        # ML suspicious is a penalty (higher = less confident)
        ml_confidence = 1.0 - (ml_suspicious * ml_weight)
        
        confidence = (timing_score * timing_weight + 
                     volume_score * volume_weight + 
                     ml_confidence * ml_weight)
        
        # Add reason tags
        reasons = []
        if timing_score > 0.7:
            reasons.append("timing")
        if volume_score > 0.7:
            reasons.append("volume")
        if ml_suspicious > 0.5:
            reasons.append("ML-suspicious")
        
        candidates.append({
            "origin_ip": origin_ip,
            "timing_score": round(timing_score, 2),
            "volume_score": round(volume_score, 2),
            "ml_suspicious": round(ml_suspicious, 2),
            "confidence": round(confidence, 2),
            "reasons": reasons
        })
    
    # Sort by confidence (highest first)
    candidates.sort(key=lambda x: x['confidence'], reverse=True)
    
    # Step 7: Build timeline
    timeline = []
    base_time = flows[0]['start_time'] if flows else datetime.now().timestamp()
    
    for flow in flows:
        for packet in flow.get('packets', [])[:10]:  # Limit to first 10 packets per flow
            timeline.append({
                "t": datetime.fromtimestamp(packet['timestamp']).strftime("%H:%M:%S"),
                "event": f"{flow['src_ip']}->{flow['dst_ip']}",
                "size": packet['size'],
                "timestamp": packet['timestamp']
            })
    
    # Sort timeline by timestamp
    timeline.sort(key=lambda x: x['timestamp'])
    
    # Step 8: Build result
    result = {
        "case_id": case_id,
        "target": config.get("honeypot_url", "http://demo.honeypot.local"),
        "exit_node": exit_node,
        "entry_node": entry_node,
        "candidates": candidates,
        "timeline": timeline,
        "metadata": {
            "analysis_time": datetime.now().isoformat(),
            "total_flows": len(flows),
            "total_candidates": len(candidates),
        }
    }
    
    print(f"Analysis complete: {len(candidates)} candidates ranked")
    return result

if __name__ == "__main__":
    # Test the correlation engine
    case_id = "test-001"
    result = run_correlation_analysis(case_id, use_demo_data=True)
    
    print("\n" + "="*50)
    print("Correlation Results")
    print("="*50)
    print(f"Case ID: {result['case_id']}")
    print(f"Target: {result['target']}")
    print(f"Exit Node: {result['exit_node']['ip']} ({result['exit_node']['nickname']})")
    print(f"\nTop Candidates:")
    for i, candidate in enumerate(result['candidates'][:5], 1):
        print(f"  {i}. {candidate['origin_ip']}: Confidence={candidate['confidence']:.2%}, "
              f"Timing={candidate['timing_score']:.2f}, Volume={candidate['volume_score']:.2f}, "
              f"ML={candidate['ml_suspicious']:.2f}, Reasons={', '.join(candidate['reasons'])}")


