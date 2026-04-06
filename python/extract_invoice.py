"""
ScoutExtract — Invoice Extraction Example
Extract structured data from an invoice in one API call.

Setup: pip install requests
Usage: SCOUTEXTRACT_API_KEY=rex_... python extract_invoice.py
"""

import os
import json
import requests

API_KEY = os.environ.get("SCOUTEXTRACT_API_KEY", "YOUR_API_KEY")
API_URL = "https://api.ramlabs.dev/v1/extract"

# Sample invoice text (you can also send PDF/image as base64)
invoice_text = """
INVOICE #INV-2024-0892

From: CloudStack Solutions Inc.
      456 Tech Boulevard, San Francisco, CA 94105
      billing@cloudstack.io

Bill To: Acme Corporation
         123 Business Ave, Suite 400
         New York, NY 10001

Date: March 15, 2024
Due Date: April 14, 2024
Payment Terms: Net 30

Description                Qty    Unit Price    Amount
---------------------------------------------------------
API Integration Service     1     $2,500.00    $2,500.00
Cloud Hosting (Monthly)     3       $199.00      $597.00
Premium Support Package     1       $500.00      $500.00
SSL Certificate             1        $49.00       $49.00

                                   Subtotal:  $3,646.00
                                   Tax (8.875%): $323.58
                                   Total Due: $3,969.58

Payment Method: Bank Transfer
Account: **** 4521
"""

response = requests.post(
    API_URL,
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    },
    json={
        "document": invoice_text,
        "schema": "invoice",
    },
)

result = response.json()

if result.get("success"):
    print("Extraction successful!\n")
    data = result["data"]

    # Access individual fields with confidence scores
    print(f"Invoice #:  {data['invoice_number']['value']}  (confidence: {data['invoice_number']['confidence']})")
    print(f"Date:       {data['date']['value']}  (confidence: {data['date']['confidence']})")
    print(f"Vendor:     {data['vendor']['value']}  (confidence: {data['vendor']['confidence']})")
    print(f"Total:      ${data['total']['value']}  (confidence: {data['total']['confidence']})")

    print(f"\nLine items:")
    for item in data["line_items"]["value"]:
        print(f"  - {item['description']}: {item['quantity']} x ${item['unit_price']} = ${item['amount']}")

    print(f"\nProcessing time: {result['meta']['processing_time_ms']}ms")
    print(f"Tokens used: {result['meta']['input_tokens']} in / {result['meta']['output_tokens']} out")
else:
    print(f"Error: {result.get('error')} — {result.get('message')}")
