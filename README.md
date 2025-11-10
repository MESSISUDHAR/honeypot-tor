# TOR-TRACE: Honeypot-aware Correlation Dashboard

> **Ethical Demo Only** - This is a university hackathon demonstration project that shows how timing and traffic pattern correlation can produce probable origin IPs behind Tor flows. This project is for educational purposes only and should only be used in authorized, ethical investigations.

## 🎯 Project Overview

TOR-TRACE is a beginner-friendly demo dashboard that visualizes how timing and traffic pattern correlation can identify probable origin IPs behind Tor flows. The system includes:

- **Tor Relay Extractor**: Fetches Tor node data from Onionoo API
- **PCAP/Flow Parser**: Parses network traffic captures into flow data
- **Flask Honeypot**: Demo/test server that logs incoming requests
- **Correlation Engine**: Python backend with IsolationForest-based anomaly detection
- **React Dashboard**: Visualizes relay paths, timelines, and ranked probable origin IPs

## 🚀 Quick Start

### Prerequisites

- Python 3.8+ (with pip and venv)
- Node.js 16+ and npm/yarn
- tshark (optional, for PCAP parsing - install via Wireshark)
- Git

### Windows Setup

```powershell
# 1. Create virtual environment
python -m venv venv
venv\Scripts\activate

# 2. Install Python dependencies
pip install -r backend/requirements.txt

# 3. Install frontend dependencies
cd frontend
npm install
cd ..

# 4. Fetch Tor nodes and train ML model
python scripts/fetch_tor_nodes.py
python scripts/train_isolation_forest.py

# 5. Start all services (in separate terminals)
# Terminal 1: Backend
python backend/main.py

# Terminal 2: Honeypot
python honeypot/app.py

# Terminal 3: Frontend
cd frontend
npm run dev
```

Or use the automated script:
```powershell
demo\run_all.bat
```

Then open http://localhost:3000 in your browser.

### Linux/macOS Setup

```bash
# 1. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Install Python dependencies
pip install -r backend/requirements.txt

# 3. Install frontend dependencies
cd frontend
npm install
cd ..

# 4. Fetch Tor nodes and train ML model
python scripts/fetch_tor_nodes.py
python scripts/train_isolation_forest.py

# 5. Start all services
# Terminal 1: Backend
python backend/main.py

# Terminal 2: Honeypot
python honeypot/app.py

# Terminal 3: Frontend
cd frontend
npm run dev
```

Or use the automated script:
```bash
chmod +x demo/run_all.sh
./demo/run_all.sh
```

## 📁 Project Structure

```
TOR-TRACE/
├── frontend/          # React app with TailwindCSS
├── backend/           # FastAPI backend
├── honeypot/          # Flask honeypot server
├── scripts/           # Python utility scripts
├── demo/              # Sample data and demo files
├── docs/              # Documentation and diagrams
├── data/              # Data storage (Tor nodes, logs)
├── models/            # ML models (pickle files)
└── logs/              # Application logs
```

## 🔧 Configuration

Edit `backend/config.yml` to customize:
- Time window for correlation (default: 5 seconds)
- Feature weights for scoring
- PCAP file paths
- Onionoo API URL

## 📊 Usage

1. **Generate Test Case**: Click "Generate Test Case" in the UI to create a demo correlation case
2. **View Dashboard**: See the relay path, timeline, and candidate origin IPs
3. **Export Report**: Download PDF report or raw JSON data

## 🧪 Testing

Run unit tests:
```bash
pytest backend/tests/
```

## ⚠️ Important Notes

- **Ethical Use Only**: This tool is for authorized, ethical investigations and educational purposes
- **No Tor Breaking**: This does not break Tor's anonymity guarantees - it only shows probable correlations based on timing/behavior patterns
- **Demo Data**: The included demo data is simulated for demonstration purposes

## 📚 Documentation

- [Quick Start Guide](quick_start.md)
- [Architecture Diagram](docs/architecture.png)
- [5-Minute Presentation Script](docs/5-minute_script.md)

## 🤝 Contributing

This is a university hackathon demo project. For questions or issues, please refer to the documentation or contact the project maintainers.

## 📄 License

This project is for educational purposes only. Use responsibly and ethically.

## 🎓 For Beginners

Start here:
1. Read [README.md](README.md) (this file) - Main documentation
2. Follow the [Quick Start Guide](quick_start.md) - Setup instructions
3. Read [BEGINNER_GUIDE.md](BEGINNER_GUIDE.md) - Learning guide
4. Explore the code - all files are well-commented for beginners
5. Check out `docs/` for architecture and explanation documents
6. See [FILE_TREE.md](FILE_TREE.md) for complete file structure
7. Check [FINAL_SUMMARY.md](FINAL_SUMMARY.md) for project summary

