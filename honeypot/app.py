"""
Flask Honeypot Server
BEGINNER NOTE: This is a simple honeypot server that logs incoming requests.
It simulates a vulnerable service that attackers might target through Tor.
Run with: python honeypot/app.py
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import csv
import os
from datetime import datetime
from pathlib import Path

app = Flask(__name__)
CORS(app)  # Allow cross-origin requests

# Log file path
LOG_FILE = os.path.join(os.path.dirname(__file__), "logs.csv")
LOG_DIR = os.path.dirname(LOG_FILE)
os.makedirs(LOG_DIR, exist_ok=True)

def log_request(ip, method, path, user_agent, payload=None):
    """
    Log request to CSV file
    BEGINNER NOTE: Each request is logged with timestamp, IP, method, path, etc.
    """
    timestamp = datetime.now().isoformat()
    
    # Check if log file exists, if not create with header
    file_exists = os.path.exists(LOG_FILE)
    
    with open(LOG_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        
        # Write header if file is new
        if not file_exists:
            writer.writerow(['timestamp', 'ip', 'method', 'path', 'user_agent', 'payload'])
        
        # Write request data
        writer.writerow([timestamp, ip, method, path, user_agent, payload or ''])
    
    print(f"[{timestamp}] {method} {path} from {ip}")

@app.route('/', methods=['GET', 'POST', 'PUT', 'DELETE'])
def index():
    """Handle all requests to root path"""
    # Get client IP (consider X-Forwarded-For for proxies)
    client_ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    if client_ip:
        client_ip = client_ip.split(',')[0].strip()
    
    # Get request details
    method = request.method
    path = request.path or '/'
    user_agent = request.headers.get('User-Agent', 'Unknown')
    
    # Get payload for POST/PUT requests
    payload = None
    if method in ['POST', 'PUT']:
        try:
            if request.is_json:
                payload = str(request.get_json())
            else:
                payload = str(request.get_data())
        except:
            payload = 'Unable to parse payload'
    
    # Log the request
    log_request(client_ip, method, path, user_agent, payload)
    
    # Return a response that looks like a real server
    # This makes the honeypot more convincing
    return jsonify({
        "status": "ok",
        "message": "Request received",
        "timestamp": datetime.now().isoformat()
    }), 200

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    """Admin endpoint - often targeted by attackers"""
    client_ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    if client_ip:
        client_ip = client_ip.split(',')[0].strip()
    
    log_request(client_ip, request.method, '/admin', 
                request.headers.get('User-Agent', 'Unknown'))
    
    return jsonify({
        "error": "Unauthorized",
        "message": "Admin access denied"
    }), 401

@app.route('/login', methods=['POST'])
def login():
    """Login endpoint - commonly attacked"""
    client_ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    if client_ip:
        client_ip = client_ip.split(',')[0].strip()
    
    payload = None
    try:
        if request.is_json:
            payload = str(request.get_json())
        else:
            payload = str(request.get_data())
    except:
        payload = 'Unable to parse payload'
    
    log_request(client_ip, 'POST', '/login', 
                request.headers.get('User-Agent', 'Unknown'), payload)
    
    return jsonify({
        "error": "Invalid credentials",
        "message": "Login failed"
    }), 401

@app.route('/api/logs', methods=['GET'])
def get_logs():
    """Get honeypot logs (for dashboard)"""
    try:
        logs = []
        if os.path.exists(LOG_FILE):
            with open(LOG_FILE, 'r') as f:
                reader = csv.DictReader(f)
                logs = list(reader)
        
        return jsonify({
            "logs": logs,
            "count": len(logs)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    print("="*50)
    print("TOR-TRACE Honeypot Server")
    print("="*50)
    print(f"Logging to: {LOG_FILE}")
    print("Server running on http://localhost:5000")
    print("="*50)
    print("\n⚠️  ETHICAL USE ONLY - This is a demo honeypot for educational purposes")
    print("="*50)
    
    # Create initial log file with header if it doesn't exist
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['timestamp', 'ip', 'method', 'path', 'user_agent', 'payload'])
    
    app.run(host='0.0.0.0', port=5000, debug=True)


