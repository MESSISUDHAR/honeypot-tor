# TOR-TRACE Beginner's Guide

## Welcome!

This guide is for beginners who want to understand and use TOR-TRACE. All code is well-commented to help you learn.

## What is TOR-TRACE?

TOR-TRACE is a demonstration tool that shows how timing and traffic pattern correlation can identify probable origin IPs behind Tor flows. It's designed for educational purposes and authorized ethical investigations.

## Project Structure

```
TOR-TRACE/
├── frontend/     # React web application (what users see)
├── backend/      # Python API server (processes data)
├── honeypot/     # Fake server that logs attacks
├── scripts/      # Python tools for analysis
├── demo/         # Demo data and startup scripts
└── docs/         # Documentation
```

## Key Concepts

### 1. Tor Network
- Tor routes traffic through multiple relays (Entry → Middle → Exit)
- This provides anonymity but timing/patterns can be analyzed
- Our tool demonstrates correlation analysis (doesn't break Tor)

### 2. Correlation Analysis
- **Timing**: Matches when traffic enters and exits Tor network
- **Volume**: Compares packet sizes and flow patterns
- **ML**: Uses machine learning to detect suspicious patterns

### 3. Confidence Scores
- Each candidate origin IP gets a confidence score (0-100%)
- Higher scores = more likely to be the origin
- Based on timing, volume, and ML analysis

## Getting Started

### Step 1: Setup
```bash
# Create virtual environment
python -m venv venv

# Activate it
# Linux/macOS:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r backend/requirements.txt
cd frontend && npm install && cd ..
```

### Step 2: Initialize Data
```bash
# Fetch Tor nodes
python scripts/fetch_tor_nodes.py

# Train ML model (takes ~30 seconds)
python scripts/train_isolation_forest.py
```

### Step 3: Start Services
```bash
# Option 1: Use automation script
# Linux/macOS:
./demo/run_all.sh
# Windows:
demo\run_all.bat

# Option 2: Start manually (3 terminals)
# Terminal 1: Backend
python backend/main.py

# Terminal 2: Honeypot
python honeypot/app.py

# Terminal 3: Frontend
cd frontend && npm run dev
```

### Step 4: Use the Dashboard
1. Open http://localhost:3000
2. Click "Generate Test Case"
3. View the results:
   - Network graph showing Tor path
   - Timeline with packet flow
   - Candidate IPs ranked by confidence
4. Export PDF or JSON report

## Understanding the Code

### Frontend (React)
- **Landing.jsx**: Home page with "Generate Test Case" button
- **Dashboard.jsx**: Main dashboard showing all results
- **NodeMap.jsx**: Network graph visualization
- **Timeline.jsx**: Timeline playback component
- **CandidateTable.jsx**: Table of candidate origin IPs

### Backend (FastAPI)
- **main.py**: API server with endpoints
  - `/generate_testcase`: Creates a new analysis
  - `/results/:id`: Gets analysis results
  - `/report/:id`: Downloads PDF report

### Scripts (Python)
- **fetch_tor_nodes.py**: Gets Tor relay data from Onionoo API
- **parse_pcap.py**: Parses network packet captures
- **train_isolation_forest.py**: Trains ML model for anomaly detection
- **run_correlation.py**: Core correlation engine
- **generate_report.py**: Creates PDF reports

### Honeypot (Flask)
- **app.py**: Fake server that logs incoming requests
- Logs to `honeypot/logs.csv`

## Key Functions

### Timing Correlation
```python
# In scripts/run_correlation.py
def calculate_timing_score(entry_time, exit_time, estimated_latency):
    # Compares entry and exit timestamps
    # Returns score 0-1 based on how well they match
```

### Volume Correlation
```python
# In scripts/run_correlation.py
def calculate_volume_score(flow1_bytes, flow2_bytes):
    # Compares packet sizes and flow volumes
    # Returns similarity score 0-1
```

### ML Anomaly Detection
```python
# In scripts/train_isolation_forest.py
def predict_anomaly(model, features):
    # Uses IsolationForest to detect suspicious patterns
    # Returns anomaly score 0-1
```

## Configuration

Edit `backend/config.yml` to customize:
- **time_window_seconds**: Time window for correlation (default: 5)
- **weights**: Feature weights (timing, volume, ML)
- **estimated_tor_latency**: Expected Tor latency (3-7 seconds)

## Common Tasks

### Generate a Test Case
1. Click "Generate Test Case" in UI
2. Wait for analysis (~2-3 seconds)
3. View results in dashboard

### Export Report
1. Click "Export PDF" button
2. PDF downloads with full analysis
3. Or click "Download JSON" for raw data

### Modify Correlation Parameters
1. Edit `backend/config.yml`
2. Restart backend server
3. Generate new test case

### Add Custom Tor Nodes
1. Edit `data/tor_nodes.json`
2. Or run `python scripts/fetch_tor_nodes.py`
3. Restart backend

## Troubleshooting

### Port Already in Use
- Backend (8000): Change port in `backend/main.py`
- Honeypot (5000): Change port in `honeypot/app.py`
- Frontend (3000): Change port in `frontend/vite.config.js`

### Module Not Found
- Make sure virtual environment is activated
- Run `pip install -r backend/requirements.txt`
- Run `cd frontend && npm install`

### ML Model Not Found
- Run `python scripts/train_isolation_forest.py`
- Model will be saved to `models/model.pkl`

### API Errors
- Make sure backend is running on port 8000
- Check browser console for errors
- Verify CORS is enabled in backend

## Learning Resources

1. **Code Comments**: All files have "BEGINNER NOTE" comments
2. **README.md**: Main project documentation
3. **quick_start.md**: Quick setup guide
4. **docs/architecture.md**: System architecture
5. **docs/5-minute_script.md**: Presentation script

## Next Steps

1. **Explore the Code**: Read through well-commented files
2. **Modify Parameters**: Try different config values
3. **Add Features**: Extend the dashboard or analysis
4. **Learn More**: Research Tor, network analysis, ML

## Ethical Use

- **Educational Purpose Only**: Tool is for learning
- **No Tor Breaking**: Does not break Tor's anonymity
- **Authorized Use Only**: Use only in authorized investigations
- **Responsible Disclosure**: Emphasize ethical use

## Getting Help

- Check README.md for detailed documentation
- Review code comments (all files are beginner-friendly)
- Check docs/ for architecture and design decisions
- Review error messages in browser console and terminal

## Summary

TOR-TRACE is a complete, working demonstration of correlation analysis for Tor flows. The code is well-commented and designed for beginners to learn from. Start with the quick start guide, explore the code, and modify it to learn more!

Happy learning! 🚀


