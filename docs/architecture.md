# TOR-TRACE Architecture

## System Overview

TOR-TRACE is a honeypot-aware correlation dashboard that analyzes Tor network flows to identify probable origin IPs based on timing and traffic patterns.

## Component Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     React Frontend                           │
│  (Dashboard, Timeline, Node Map, Candidate Table)           │
└──────────────────────┬──────────────────────────────────────┘
                       │ HTTP/REST API
┌──────────────────────▼──────────────────────────────────────┐
│                   FastAPI Backend                            │
│  - /nodes (Tor nodes)                                        │
│  - /parse_pcap (PCAP parsing)                                │
│  - /generate_testcase (Correlation analysis)                 │
│  - /results/:case_id (Get results)                           │
│  - /report/:case_id (PDF export)                             │
└──────────────────────┬──────────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
┌───────▼──────┐ ┌─────▼──────┐ ┌────▼──────┐
│   Scripts    │ │  Honeypot  │ │   ML      │
│              │ │            │ │   Model   │
│ - fetch_tor  │ │ - Flask    │ │ - Isolation│
│ - parse_pcap │ │ - Logs CSV │ │   Forest  │
│ - correlation│ │            │ │ - model.pkl│
│ - report     │ └────────────┘ └───────────┘
└──────────────┘
        │
┌───────▼──────────────────────────────────────┐
│              Data Storage                     │
│  - data/tor_nodes.json                       │
│  - data/results/                             │
│  - data/reports/                             │
│  - honeypot/logs.csv                         │
│  - models/model.pkl                          │
└──────────────────────────────────────────────┘
```

## Data Flow

1. **Tor Node Fetching**: Script fetches Tor relay data from Onionoo API
2. **PCAP Parsing**: Network captures are parsed into flow data
3. **Honeypot Logging**: Honeypot server logs incoming requests
4. **Correlation Analysis**: Engine matches flows based on timing and volume
5. **ML Analysis**: IsolationForest model scores flows for anomalies
6. **Ranking**: Candidates are ranked by combined confidence score
7. **Visualization**: Frontend displays results in interactive dashboard

## Key Algorithms

### Timing Correlation
- Compares entry and exit node timestamps
- Uses estimated Tor latency (3-7 seconds)
- Calculates similarity score based on time difference

### Volume Correlation
- Compares packet sizes and flow volumes
- Normalizes differences to similarity score (0-1)
- Considers mean and standard deviation of packet sizes

### ML Anomaly Detection
- Uses IsolationForest to detect anomalous patterns
- Features: inter-arrival time, packet size mean/std, flow duration, packet count
- Converts anomaly score to suspicious factor (0-1)

### Confidence Scoring
- Weighted combination: Timing (40%) + Volume (30%) + ML (30%)
- ML suspicious score is used as penalty
- Final confidence score ranks candidates

## Technology Stack

- **Frontend**: React, TailwindCSS, ReactFlow, Vite
- **Backend**: FastAPI, Python
- **Honeypot**: Flask
- **ML**: scikit-learn IsolationForest
- **PCAP Parsing**: Scapy
- **PDF Generation**: ReportLab
- **Data Storage**: JSON files, CSV logs

## Security & Ethics

- **Ethical Use Only**: Tool is for authorized, ethical investigations
- **No Tor Breaking**: Does not break Tor's anonymity guarantees
- **Educational Purpose**: Designed for learning and demonstration
- **Responsible Disclosure**: Emphasizes ethical use in all documentation

## Deployment

- **Development**: Local servers (backend: 8000, honeypot: 5000, frontend: 3000)
- **Production**: Can be deployed using Docker, cloud services, or traditional hosting
- **Requirements**: Python 3.8+, Node.js 16+, optional: tshark for PCAP parsing

## Extension Points

- **Real-time Analysis**: Stream processing for live correlation
- **Additional ML Models**: Multiple models for ensemble learning
- **Database Integration**: Replace file storage with database
- **API Enhancements**: GraphQL, WebSocket for real-time updates
- **Visualization**: 3D network graphs, advanced timeline views


