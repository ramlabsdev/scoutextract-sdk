#!/bin/bash
# ScoutExtract — cURL Examples
# Replace YOUR_API_KEY with your actual API key from https://extract.ramlabs.dev/dashboard

API_KEY="${SCOUTEXTRACT_API_KEY:-YOUR_API_KEY}"
API_URL="https://api.ramlabs.dev/v1/extract"

echo "=== Example 1: Invoice Extraction ==="
curl -s -X POST "$API_URL" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "document": "INVOICE #2024-0892\nDate: March 15, 2024\nVendor: Acme Corp\nItem: API Integration - $2,500.00\nItem: Hosting (3 months) - $597.00\nSubtotal: $3,097.00\nTax: $274.86\nTotal: $3,371.86",
    "schema": "invoice"
  }' | python3 -m json.tool

echo ""
echo "=== Example 2: Receipt Extraction ==="
curl -s -X POST "$API_URL" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "document": "WHOLE FOODS MARKET\n1234 Organic Ave, Austin TX\n03/15/2024 2:34 PM\n\nOrganic Bananas      $1.99\nAlmond Milk 64oz     $4.49\nAvocados (3)         $5.97\nSourdough Bread      $5.99\nFree Range Eggs      $6.49\n\nSubtotal:           $24.93\nTax:                 $1.87\nTotal:              $26.80\nVisa *4521",
    "schema": "receipt"
  }' | python3 -m json.tool

echo ""
echo "=== Example 3: Custom Schema ==="
curl -s -X POST "$API_URL" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "document": "LEASE AGREEMENT\nTenant: John Smith\nLandlord: Bay Property Management LLC\nProperty: 456 Oak Street, Apt 3B, San Francisco, CA 94102\nMonthly Rent: $3,200\nLease Start: April 1, 2024\nLease End: March 31, 2025\nSecurity Deposit: $6,400\nPet Policy: No pets allowed\nParking: 1 assigned spot included",
    "schema": {
      "tenant_name": {"type": "string"},
      "landlord": {"type": "string"},
      "address": {"type": "string"},
      "monthly_rent": {"type": "number"},
      "lease_start": {"type": "string", "description": "Start date in ISO format"},
      "lease_end": {"type": "string", "description": "End date in ISO format"},
      "security_deposit": {"type": "number"},
      "pet_policy": {"type": "string"},
      "parking_included": {"type": "boolean"}
    }
  }' | python3 -m json.tool

echo ""
echo "=== Example 4: PDF Extraction (base64) ==="
echo "# To extract from a PDF file:"
echo "# PDF_B64=\$(base64 -i invoice.pdf)"
echo "# curl -X POST \$API_URL \\"
echo "#   -H \"Authorization: Bearer \$API_KEY\" \\"
echo "#   -H \"Content-Type: application/json\" \\"
echo "#   -d \"{\\\"document\\\": \\\"\$PDF_B64\\\", \\\"documentType\\\": \\\"pdf\\\", \\\"schema\\\": \\\"invoice\\\"}\""
