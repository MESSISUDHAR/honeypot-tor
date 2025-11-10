# TOR-TRACE Project Summary

## Project Overview

TOR-TRACE is a complete, beginner-friendly demonstration of how timing and traffic pattern correlation can identify probable origin IPs behind Tor flows. The project includes a full-stack application with frontend, backend, honeypot, and analysis tools.

## File Structure

```
TOR-TRACE/
├── frontend/                 # React application
│   ├── src/
│   │   ├── components/      # React components
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Landing.jsx
│   │   │   ├── NodeMap.jsx
│   │   │   ├── Timeline.jsx
│   │   │   └── CandidateTable.jsx
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
├── backend/                  # FastAPI backend
│   ├── main.py              # Main API server
│   ├── config.yml           # Configuration
│   ├── requirements.txt     # Python dependencies
│   └── tests/               # Unit tests
│       └── test_correlation.py
├── honeypot/                 # Flask honeypot
│   ├── app.py               # Honeypot server
│   ├── requirements.txt     # Honeypot dependencies
│   └── logs.csv             # Sample logs
├── scripts/                  # Python utility scripts
│   ├── fetch_tor_nodes.py   # Fetch Tor nodes from Onionoo
│   ├── parse_pcap.py        # Parse PCAP files
│   ├── train_isolation_forest.py  # Train ML model
│   ├── run_correlation.py   # Core correlation engine
│   └── generate_report.py   # PDF report generation
├── demo/                     # Demo data and scripts
│   ├── run_all.sh          # Start all services (Linux/macOS)
│   └── run_all.bat         # Start all services (Windows)
├── docs/                     # Documentation
│   ├── architecture.md      # Architecture documentation
│   ├── architecture.svg     # Architecture diagram
│   ├── architecture.txt     # Text architecture diagram
│   └── 5-minute_script.md   # Presentation script
├── data/                     # Data storage
│   ├── tor_nodes.json       # Tor node data
│   └── reports/             # Generated PDF reports
├── models/                   # ML models
│   └── model.pkl            # Trained IsolationForest model
├── logs/                     # Application logs
├── README.md                 # Main README
├── quick_start.md           # Quick start guide
├── Makefile                 # Make commands
└── .gitignore              # Git ignore file
```

## Key Features

### Frontend
- React dashboard with TailwindCSS
- Interactive network graph (ReactFlow)
- Timeline playback with play/pause
- Candidate origin IP table with confidence scores
- PDF and JSON export functionality

### Backend
- FastAPI REST API
- Endpoints for nodes, PCAP parsing, test case generation, results, and reports
- CORS-enabled for frontend communication
- Configuration via YAML file

### Honeypot
- Flask server that logs incoming requests
- CSV logging for request data
- Multiple endpoints (/admin, /login, etc.)
- Health check endpoint

### Scripts
- **fetch_tor_nodes.py**: Fetches Tor relay data from Onionoo API
- **parse_pcap.py**: Parses PCAP files using Scapy (with demo data fallback)
- **train_isolation_forest.py**: Trains ML model on synthetic data
- **run_correlation.py**: Core correlation engine with timing/volume/ML scoring
- **generate_report.py**: Creates PDF reports using ReportLab

### Analysis
- **Timing Correlation**: Matches entry/exit node timestamps
- **Volume Correlation**: Compares packet sizes and flow volumes
- **ML Anomaly Detection**: IsolationForest for suspicious pattern detection
- **Confidence Scoring**: Weighted combination (40% timing, 30% volume, 30% ML)

## Getting Started

### Prerequisites
- Python 3.8+
- Node.js 16+
- pip and npm/yarn

### Quick Start
1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate venv: `source venv/bin/activate` (Linux/macOS) or `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r backend/requirements.txt && cd frontend && npm install`
5. Fetch nodes and train model: `python scripts/fetch_tor_nodes.py && python scripts/train_isolation_forest.py`
6. Start services: Use `demo/run_all.sh` (Linux/macOS) or `demo/run_all.bat` (Windows)
7. Open browser: http://localhost:3000

## Configuration

Edit `backend/config.yml` to customize:
- Time window for correlation
- Feature weights (timing, volume, ML)
- PCAP file paths
- Onionoo API URL
- ML model settings

## Testing

Run unit tests:
```bash
pytest backend/tests/
```

## Ethical Considerations

- **Educational Purpose Only**: Tool is for learning and demonstration
- **No Tor Breaking**: Does not break Tor's anonymity guarantees
- **Authorized Use Only**: Should only be used in authorized, ethical investigations
- **Responsible Disclosure**: Emphasizes ethical use in all documentation

## Documentation

- **README.md**: Main project documentation
- **quick_start.md**: Quick start guide for beginners
- **docs/architecture.md**: Detailed architecture documentation
- **docs/5-minute_script.md**: Presentation script for hackathon
- **docs/architecture.svg**: Visual architecture diagram

## Technology Stack

- **Frontend**: React, TailwindCSS, ReactFlow, Vite
- **Backend**: FastAPI, Python
- **Honeypot**: Flask
- **ML**: scikit-learn IsolationForest
- **PCAP Parsing**: Scapy
- **PDF Generation**: ReportLab
- **Data Storage**: JSON, CSV, PDF, Pickle

## Next Steps for Beginners

1. Read the README.md and quick_start.md
2. Explore the code - all files are well-commented
3. Run the demo and explore the dashboard
4. Modify config.yml to see how parameters affect results
5. Check out the documentation in docs/ for architecture details

## Support

For questions or issues, refer to:
- README.md for setup instructions
- quick_start.md for troubleshooting
- Code comments for implementation details
- docs/ for architecture and design decisions

## License

This project is for educational purposes only. Use responsibly and ethically.


