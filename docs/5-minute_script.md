# TOR-TRACE 5-Minute Presentation Script

## Slide 1: Introduction (30 seconds)

"Good morning/afternoon! Today I'm presenting TOR-TRACE, a honeypot-aware correlation dashboard that demonstrates how timing and traffic pattern analysis can identify probable origin IPs behind Tor flows.

**Important note**: This is an ethical demo tool for educational purposes only. It does not break Tor's anonymity guarantees and should only be used in authorized investigations."

## Slide 2: Problem Statement (45 seconds)

"Tor provides anonymity by routing traffic through multiple relays, making it difficult to trace the origin of network requests. However, researchers have shown that timing and traffic pattern correlation can sometimes identify probable origin IPs.

Our tool demonstrates this concept using:
- **Timing correlation**: Matching entry and exit node timestamps
- **Volume correlation**: Comparing packet sizes and flow patterns
- **ML anomaly detection**: Using IsolationForest to identify suspicious patterns"

## Slide 3: System Architecture (60 seconds)

"TOR-TRACE consists of four main components:

1. **Tor Relay Extractor**: Fetches Tor node data from the Onionoo API
2. **PCAP Parser**: Extracts flow information from network captures
3. **Correlation Engine**: Matches flows based on timing and volume patterns, plus ML anomaly detection
4. **React Dashboard**: Visualizes relay paths, timelines, and ranked candidate origin IPs

The system works by:
- Capturing network traffic at entry and exit nodes
- Correlating timing and volume patterns
- Using machine learning to identify anomalous flows
- Ranking probable origin IPs by confidence score"

## Slide 4: Demo (90 seconds)

"Let me show you the dashboard in action.

[Live Demo]
1. Click 'Generate Test Case' to create a correlation analysis
2. Show the network graph with relay path visualization
3. Demonstrate the timeline playback
4. Highlight the ranked candidate origin IPs with confidence scores
5. Export a PDF report

The dashboard shows:
- **Network Graph**: Visual representation of the Tor circuit (Entry → Middle → Exit → Target)
- **Timeline**: Animated packet flow with play/pause controls
- **Candidate Table**: Ranked list of probable origin IPs with timing, volume, and ML scores"

## Slide 5: Technical Details (60 seconds)

"Key technical features:

- **Correlation Algorithm**: Combines timing scores (based on Tor latency estimates) and volume scores (packet size similarity)
- **ML Model**: IsolationForest trained on normal and anomalous flow patterns
- **Confidence Scoring**: Weighted combination of timing (40%), volume (30%), and ML anomaly (30%)
- **Feature Engineering**: Inter-arrival time, packet size mean/std, flow duration, packet count

The system is designed to be:
- **Beginner-friendly**: Well-commented code, clear documentation
- **Demo-ready**: Includes sample data for immediate testing
- **Extensible**: Modular design allows easy customization"

## Slide 6: Ethical Considerations (30 seconds)

"**Important**: This tool is for educational and authorized ethical use only.

- Does NOT break Tor's anonymity guarantees
- Provides probable correlations, not definitive identifications
- Should only be used in authorized investigations
- Designed for university hackathon demonstration

We emphasize responsible use and ethical considerations in all documentation."

## Slide 7: Results & Future Work (45 seconds)

"TOR-TRACE successfully demonstrates:
- Timing and volume correlation analysis
- ML-based anomaly detection
- Interactive visualization of Tor relay paths
- Confidence-based ranking of candidate origin IPs

Future improvements could include:
- Real-time correlation analysis
- Additional ML models and features
- Integration with more data sources
- Enhanced visualization capabilities"

## Slide 8: Conclusion (30 seconds)

"TOR-TRACE is a working demonstration of timing and traffic pattern correlation for Tor flow analysis. It provides an educational tool for understanding network forensics while emphasizing ethical use.

Thank you for your attention! Questions?"

---

## Quick Reference Notes

- **Total Time**: ~5 minutes
- **Key Points**: Ethical use, correlation analysis, ML detection, visualization
- **Demo Focus**: Show the dashboard, network graph, timeline, and candidate ranking
- **Emphasize**: Educational purpose, does not break Tor, authorized use only

## Common Questions & Answers

**Q: Does this break Tor?**
A: No, this demonstrates correlation analysis based on timing and behavior patterns. It does not break Tor's cryptographic anonymity guarantees.

**Q: How accurate is it?**
A: The tool provides probable correlations with confidence scores. It's a demonstration tool, not a production system.

**Q: Can this be used maliciously?**
A: The tool is designed for educational and authorized ethical use only. We strongly emphasize responsible use in all documentation.

**Q: What makes a good candidate?**
A: High timing correlation (matching entry/exit timestamps), similar volume patterns, and low ML anomaly scores.


