"""
ScoutExtract — Custom Schema Example
Define your own extraction schema for any document type.

Setup: pip install requests
Usage: SCOUTEXTRACT_API_KEY=rex_... python custom_schema.py
"""

import os
import json
import requests

API_KEY = os.environ.get("SCOUTEXTRACT_API_KEY", "YOUR_API_KEY")
API_URL = "https://api.ramlabs.dev/v1/extract"

# Example: Extract product info from a product listing
product_listing = """
Apple MacBook Pro 16" (2024)
Model: MYW83LL/A

Processor: Apple M4 Pro chip (14-core CPU, 20-core GPU)
Memory: 48GB unified memory
Storage: 1TB SSD
Display: 16.2-inch Liquid Retina XDR, 3456x2234, ProMotion (120Hz)
Battery: Up to 24 hours

Ports: 3x Thunderbolt 5, HDMI 2.1, SD card slot, MagSafe 3, headphone jack
Connectivity: Wi-Fi 6E, Bluetooth 5.3
Weight: 4.7 pounds (2.14 kg)

Price: $2,999.00
Availability: In Stock
Color: Space Black

Rating: 4.8/5 (2,341 reviews)
"""

# Define a custom schema matching the fields you need
custom_schema = {
    "product_name": {"type": "string", "description": "Full product name"},
    "model_number": {"type": "string", "description": "Model or SKU number"},
    "processor": {"type": "string", "description": "CPU/processor specification"},
    "memory_gb": {"type": "number", "description": "RAM in gigabytes"},
    "storage": {"type": "string", "description": "Storage type and capacity"},
    "display": {
        "type": "object",
        "description": "Display specifications",
        "properties": {
            "size_inches": {"type": "number"},
            "resolution": {"type": "string"},
            "refresh_rate": {"type": "string"},
        },
    },
    "price_usd": {"type": "number", "description": "Price in US dollars"},
    "in_stock": {"type": "boolean", "description": "Whether the product is available"},
    "rating": {"type": "number", "description": "Customer rating out of 5"},
    "review_count": {"type": "number", "description": "Number of customer reviews"},
    "weight_kg": {"type": "number", "description": "Weight in kilograms"},
    "ports": {
        "type": "array",
        "description": "List of available ports/connections",
        "items": {"type": "string"},
    },
}

response = requests.post(
    API_URL,
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    },
    json={
        "document": product_listing,
        "schema": custom_schema,
    },
)

result = response.json()

if result.get("success"):
    print("Custom extraction successful!\n")
    print(json.dumps(result["data"], indent=2))
    print(f"\nProcessing time: {result['meta']['processing_time_ms']}ms")
else:
    print(f"Error: {result.get('error')} — {result.get('message')}")
