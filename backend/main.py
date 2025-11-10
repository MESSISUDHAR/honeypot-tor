"""
TOR-TRACE Backend Main Application
BEGINNER NOTE: This is the main FastAPI server that handles all API requests.
Run this with: python backend/main.py
"""

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import yaml
import json
import os
import uuid
import shutil
from datetime import datetime
import sys

# Add scripts directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from scripts.run_correlation import run_correlation_analysis
from scripts.parse_pcap import parse_pcap_file
from scripts.fetch_tor_nodes import load_tor_nodes

app = FastAPI(title="TOR-TRACE API", description="Honeypot-aware Correlation Dashboard API")

# CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load configuration
config_path = os.path.join(os.path.dirname(__file__), "config.yml")
with open(config_path, 'r') as f:
    config = yaml.safe_load(f)

# Data models
class TestCaseRequest(BaseModel):
    use_demo_data: bool = True

class CorrelationResult(BaseModel):
    case_id: str
    target: str
    exit_node: Dict[str, Any]
    candidates: List[Dict[str, Any]]
    timeline: List[Dict[str, Any]]

# Storage for results (in production, use a database)
results_store: Dict[str, Dict[str, Any]] = {}

@app.get("/")
def root():
    """Root endpoint - health check"""
    return {"status": "ok", "message": "TOR-TRACE API is running"}

@app.get("/nodes")
def get_nodes():
    """
    Get Tor nodes from Onionoo API
    BEGINNER NOTE: This endpoint returns all Tor relay nodes fetched from the Tor network
    """
    try:
        nodes = load_tor_nodes()
        return {"nodes": nodes, "count": len(nodes)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading nodes: {str(e)}")

@app.post("/parse_pcap")
async def parse_pcap(file: Optional[UploadFile] = File(None)):
    """
    Parse PCAP file and extract flows
    BEGINNER NOTE: Upload a PCAP file or use demo data. Returns flow information.
    """
    try:
        if file:
            # Save uploaded file temporarily
            temp_path = f"data/temp_{uuid.uuid4().hex}.pcap"
            with open(temp_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
            
            flows = parse_pcap_file(temp_path)
            os.remove(temp_path)  # Clean up
        else:
            # Use demo PCAP
            demo_pcap = config.get("demo_pcap_path", "demo/sample.pcap")
            flows = parse_pcap_file(demo_pcap)
        
        return {"flows": flows, "count": len(flows)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error parsing PCAP: {str(e)}")

@app.post("/generate_testcase")
def generate_testcase(request: TestCaseRequest = TestCaseRequest()):
    """
    Generate a test case with correlation analysis
    BEGINNER NOTE: This creates a demo correlation case. It simulates Tor traffic
    and runs the correlation engine to find probable origin IPs.
    """
    try:
        case_id = f"case-{uuid.uuid4().hex[:8]}"
        
        # Run correlation analysis
        result = run_correlation_analysis(
            case_id=case_id,
            use_demo_data=request.use_demo_data
        )
        
        # Store result
        results_store[case_id] = result
        
        return {
            "case_id": case_id,
            "status": "success",
            "message": "Test case generated successfully",
            "result": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating test case: {str(e)}")

@app.get("/results/{case_id}")
def get_results(case_id: str):
    """
    Get correlation results for a specific case
    BEGINNER NOTE: Retrieve the correlation analysis results for a case ID.
    """
    if case_id not in results_store:
        raise HTTPException(status_code=404, detail="Case not found")
    
    return results_store[case_id]

@app.get("/report/{case_id}")
def get_report(case_id: str):
    """
    Generate and download PDF report for a case
    BEGINNER NOTE: Creates a PDF report with the correlation analysis results.
    """
    if case_id not in results_store:
        raise HTTPException(status_code=404, detail="Case not found")
    
    try:
        # Import here to avoid circular dependencies
        sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
        from scripts.generate_report import generate_pdf_report
        
        result = results_store[case_id]
        report_path = generate_pdf_report(case_id, result)
        
        return FileResponse(
            report_path,
            media_type="application/pdf",
            filename=f"tor-trace-report-{case_id}.pdf"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating report: {str(e)}")

@app.get("/cases")
def list_cases():
    """List all generated cases"""
    return {
        "cases": list(results_store.keys()),
        "count": len(results_store)
    }

if __name__ == "__main__":
    import uvicorn
    # BEGINNER NOTE: This starts the FastAPI server on port 8000
    uvicorn.run(app, host="0.0.0.0", port=8000)

