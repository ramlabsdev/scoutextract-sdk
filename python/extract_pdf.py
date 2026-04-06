"""
ScoutExtract — PDF Extraction Example
Extract structured data from a PDF file.

Setup: pip install requests
Usage: SCOUTEXTRACT_API_KEY=rex_... python extract_pdf.py invoice.pdf
"""

import os
import sys
import base64
import json
import requests

API_KEY = os.environ.get("SCOUTEXTRACT_API_KEY", "YOUR_API_KEY")
API_URL = "https://api.ramlabs.dev/v1/extract"


def extract_from_pdf(file_path: str, schema: str = "invoice"):
    """Extract structured data from a PDF file."""

    # Read and encode the PDF
    with open(file_path, "rb") as f:
        pdf_base64 = base64.b64encode(f.read()).decode("utf-8")

    print(f"Sending {file_path} ({len(pdf_base64)} bytes encoded)...")

    response = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "document": pdf_base64,
            "documentType": "pdf",
            "schema": schema,
        },
    )

    result = response.json()

    if result.get("success"):
        print("\nExtraction successful!")
        print(json.dumps(result["data"], indent=2))
        print(f"\nProcessing time: {result['meta']['processing_time_ms']}ms")
    else:
        print(f"Error: {result.get('error')} — {result.get('message')}")

    return result


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_pdf.py <file.pdf> [schema]")
        print("  schema: invoice, receipt, resume, contract (default: invoice)")
        sys.exit(1)

    file_path = sys.argv[1]
    schema = sys.argv[2] if len(sys.argv) > 2 else "invoice"

    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        sys.exit(1)

    extract_from_pdf(file_path, schema)
