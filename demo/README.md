# Demo Data and Scripts

## Demo Data

This directory contains demo data and automation scripts for TOR-TRACE.

### Sample PCAP Files

The project uses demo flow data generated programmatically. In a real deployment, you would use actual PCAP files captured from network monitoring.

To use real PCAP files:
1. Place your PCAP file in the `demo/` directory
2. Update `backend/config.yml` to point to your PCAP file
3. Run the correlation analysis

### Honeypot Logs

Sample honeypot logs are provided in `honeypot/logs.csv`. These logs show example requests that would be captured by the honeypot server.

## Automation Scripts

### run_all.sh (Linux/macOS)

Starts all services (backend, honeypot, frontend) in the background.

Usage:
```bash
chmod +x demo/run_all.sh
./demo/run_all.sh
```

### run_all.bat (Windows)

Starts all services in separate command windows.

Usage:
```powershell
demo\run_all.bat
```

## Demo Test Cases

The system includes demo test cases that can be generated without real Tor traffic:

1. **Generate Test Case**: Click "Generate Test Case" in the UI
2. **View Results**: See the correlation analysis with demo data
3. **Export Report**: Download PDF or JSON reports

## Customizing Demo Data

To customize demo data:

1. **Tor Nodes**: Edit `data/tor_nodes.json` or run `scripts/fetch_tor_nodes.py`
2. **Honeypot Logs**: Edit `honeypot/logs.csv` or let the honeypot generate logs
3. **Flow Data**: Modify `scripts/parse_pcap.py` `get_demo_flows()` function
4. **ML Model**: Retrain with `scripts/train_isolation_forest.py`

## Notes

- Demo data is synthetic and designed for demonstration purposes
- Real Tor traffic analysis would require actual network captures
- The demo data shows the correlation process but does not represent real attacks
- All demo data is ethical and legal for educational use


