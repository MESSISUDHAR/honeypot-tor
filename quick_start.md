# Quick Start Guide

This guide will help you get TOR-TRACE running in 5 minutes.

## Step 1: Install Prerequisites

### Windows
1. Install Python 3.8+ from [python.org](https://www.python.org/downloads/)
2. Install Node.js from [nodejs.org](https://nodejs.org/)
3. (Optional) Install Wireshark for tshark PCAP parsing

### Linux/macOS
```bash
# Ubuntu/Debian
sudo apt-get install python3 python3-pip nodejs npm

# macOS (with Homebrew)
brew install python3 node
```

## Step 2: Clone and Setup

```bash
# Navigate to project directory
cd TOR-TRACE

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r backend/requirements.txt
cd frontend && npm install && cd ..
```

## Step 3: Initialize Data

```bash
# Fetch Tor node data
python scripts/fetch_tor_nodes.py

# Train ML model (takes ~30 seconds)
python scripts/train_isolation_forest.py
```

## Step 4: Start Services

### Option A: Automated (Recommended)

**Windows:**
```powershell
demo\run_all.bat
```

**Linux/macOS:**
```bash
chmod +x demo/run_all.sh
./demo/run_all.sh
```

### Option B: Manual (3 Terminal Windows)

**Terminal 1 - Backend:**
```bash
python backend/main.py
```

**Terminal 2 - Honeypot:**
```bash
python honeypot/app.py
```

**Terminal 3 - Frontend:**
```bash
cd frontend
npm run dev
```

## Step 5: Open Dashboard

Open your browser and navigate to:
```
http://localhost:3000
```

## Step 6: Generate Test Case

1. Click the "Generate Test Case" button
2. Wait for the correlation to complete (~2-3 seconds)
3. View the results:
   - **Network Graph**: Shows the Tor relay path
   - **Timeline**: Animated packet flow
   - **Candidate IPs**: Ranked list of probable origin IPs
4. Click "Export PDF" to download the report

## Troubleshooting

### Port Already in Use
If port 3000, 8000, or 5000 is already in use:
- Backend: Edit `backend/main.py` and change the port
- Frontend: Edit `frontend/package.json` scripts or create `.env` file
- Honeypot: Edit `honeypot/app.py` and change the port

### Module Not Found
Make sure your virtual environment is activated and dependencies are installed:
```bash
pip install -r backend/requirements.txt
cd frontend && npm install
```

### ML Model Not Found
Run the training script:
```bash
python scripts/train_isolation_forest.py
```

## Next Steps

- Read the [README.md](README.md) for detailed documentation
- Explore the code - all files are well-commented
- Check out `docs/` for architecture diagrams and presentation materials
- Modify `backend/config.yml` to customize correlation parameters

## Getting Help

- Check the main [README.md](README.md)
- Review code comments (all files are beginner-friendly)
- Check `docs/` for architecture and explanation documents


