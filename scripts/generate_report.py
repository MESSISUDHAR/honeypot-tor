"""
Generate PDF Report from Correlation Results
BEGINNER NOTE: This script creates a PDF report with correlation analysis results.
Uses ReportLab for PDF generation. Run with: python scripts/generate_report.py
"""

import os
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from datetime import datetime
from typing import Dict, Any, Optional

def generate_pdf_report(case_id: str, result: Dict[str, Any], output_path: Optional[str] = None) -> str:
    """
    Generate PDF report from correlation results
    BEGINNER NOTE: Creates a professional PDF report with all analysis results
    """
    if output_path is None:
        output_dir = "data/reports"
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, f"report-{case_id}.pdf")
    
    # Create PDF document
    doc = SimpleDocTemplate(output_path, pagesize=letter)
    story = []
    
    # Styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1e40af'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#1e40af'),
        spaceAfter=12,
        spaceBefore=12
    )
    
    # Title
    story.append(Paragraph("TOR-TRACE Correlation Report", title_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Case Information
    story.append(Paragraph("Case Information", heading_style))
    case_data = [
        ["Case ID:", case_id],
        ["Analysis Time:", result.get('metadata', {}).get('analysis_time', 'N/A')],
        ["Target:", result.get('target', 'N/A')],
        ["Total Flows:", str(result.get('metadata', {}).get('total_flows', 0))],
        ["Total Candidates:", str(result.get('metadata', {}).get('total_candidates', 0))],
    ]
    
    case_table = Table(case_data, colWidths=[2*inch, 4*inch])
    case_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.grey),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('BACKGROUND', (1, 0), (1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(case_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Exit Node Information
    story.append(Paragraph("Exit Node Information", heading_style))
    exit_node = result.get('exit_node', {})
    exit_data = [
        ["IP Address:", exit_node.get('ip', 'N/A')],
        ["Nickname:", exit_node.get('nickname', 'N/A')],
        ["Country:", exit_node.get('country', 'N/A')],
        ["Fingerprint:", exit_node.get('fingerprint', 'N/A')[:40] + '...' if len(exit_node.get('fingerprint', '')) > 40 else exit_node.get('fingerprint', 'N/A')],
    ]
    
    exit_table = Table(exit_data, colWidths=[2*inch, 4*inch])
    exit_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.grey),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('BACKGROUND', (1, 0), (1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(exit_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Candidate Origin IPs
    story.append(Paragraph("Candidate Origin IPs (Ranked by Confidence)", heading_style))
    
    candidates = result.get('candidates', [])
    if candidates:
        # Table header
        candidate_data = [["Rank", "Origin IP", "Confidence", "Timing", "Volume", "ML Score", "Reasons"]]
        
        # Add candidate rows
        for i, candidate in enumerate(candidates[:10], 1):  # Top 10
            candidate_data.append([
                str(i),
                candidate.get('origin_ip', 'N/A'),
                f"{candidate.get('confidence', 0):.2%}",
                f"{candidate.get('timing_score', 0):.2f}",
                f"{candidate.get('volume_score', 0):.2f}",
                f"{candidate.get('ml_suspicious', 0):.2f}",
                ', '.join(candidate.get('reasons', []))
            ])
        
        candidate_table = Table(candidate_data, colWidths=[0.5*inch, 1.2*inch, 1*inch, 0.8*inch, 0.8*inch, 0.8*inch, 2*inch])
        candidate_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e40af')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey])
        ]))
        story.append(candidate_table)
    else:
        story.append(Paragraph("No candidates found.", styles['Normal']))
    
    story.append(Spacer(1, 0.3*inch))
    
    # Timeline Summary
    story.append(Paragraph("Timeline Summary", heading_style))
    timeline = result.get('timeline', [])
    if timeline:
        timeline_text = f"Total events: {len(timeline)}\n"
        timeline_text += f"First event: {timeline[0].get('t', 'N/A')}\n"
        timeline_text += f"Last event: {timeline[-1].get('t', 'N/A')}\n"
        story.append(Paragraph(timeline_text, styles['Normal']))
    else:
        story.append(Paragraph("No timeline data available.", styles['Normal']))
    
    story.append(Spacer(1, 0.3*inch))
    
    # Footer
    story.append(Spacer(1, 0.5*inch))
    footer_text = "TOR-TRACE - Ethical Demo Only - For Authorized Investigations"
    story.append(Paragraph(footer_text, ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=8,
        textColor=colors.grey,
        alignment=TA_CENTER
    )))
    
    # Build PDF
    doc.build(story)
    
    return output_path

if __name__ == "__main__":
    # Test report generation
    test_result = {
        "case_id": "test-001",
        "target": "http://demo.honeypot.local",
        "exit_node": {
            "ip": "45.33.2.1",
            "nickname": "DemoExit",
            "country": "NL",
            "fingerprint": "C3D4E5F6G7H8I9J0K1L2M3N4O5P6Q7R8S9T0U1V2"
        },
        "candidates": [
            {
                "origin_ip": "103.11.44.67",
                "timing_score": 0.92,
                "volume_score": 0.88,
                "ml_suspicious": 0.1,
                "confidence": 0.87,
                "reasons": ["timing", "volume"]
            },
            {
                "origin_ip": "103.11.44.98",
                "timing_score": 0.55,
                "volume_score": 0.35,
                "ml_suspicious": 0.45,
                "confidence": 0.41,
                "reasons": ["ML-suspicious"]
            }
        ],
        "timeline": [
            {"t": "10:00:05", "event": "Origin->Entry", "size": 800},
            {"t": "10:00:07", "event": "Entry->Middle", "size": 750},
        ],
        "metadata": {
            "analysis_time": datetime.now().isoformat(),
            "total_flows": 4,
            "total_candidates": 2
        }
    }
    
    output = generate_pdf_report("test-001", test_result)
    print(f"Report generated: {output}")

