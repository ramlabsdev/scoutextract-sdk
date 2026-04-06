<p align="center">
  <h1 align="center">ScoutExtract</h1>
  <p align="center"><strong>AI-Powered Structured Data Extraction API</strong></p>
  <p align="center">One API call: document + schema → clean typed JSON with confidence scores</p>
</p>

<p align="center">
  <a href="https://extract.ramlabs.dev/docs">Docs</a> &bull;
  <a href="https://extract.ramlabs.dev/dashboard">Dashboard</a> &bull;
  <a href="https://extract.ramlabs.dev/docs/api-reference">API Reference</a> &bull;
  <a href="https://extract.ramlabs.dev">Website</a>
</p>

---

## What is ScoutExtract?

ScoutExtract is a REST API that extracts structured data from any document. Send a PDF, image, or text along with a JSON schema describing the fields you want — get back clean, typed JSON with per-field confidence scores.

**Use cases:**
- Invoice & receipt parsing for accounting
- Resume/CV data extraction for HR
- Contract clause extraction for legal
- Any document → structured data pipeline

## Quick Start

### 1. Get your API key

Sign up free at [extract.ramlabs.dev/dashboard](https://extract.ramlabs.dev/dashboard) — no credit card required.

### 2. Make your first extraction

**cURL:**
```bash
curl -X POST https://api.ramlabs.dev/v1/extract \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "document": "INVOICE #2024-0892\nDate: March 15, 2024\nBill To: Acme Corporation\n123 Business Ave, Suite 400\nNew York, NY 10001\n\nDescription          Qty    Unit Price    Amount\nAPI Integration       1     $2,500.00    $2,500.00\nMonthly Hosting       3       $199.00      $597.00\nPremium Support       1       $500.00      $500.00\n\nSubtotal: $3,597.00\nTax (8.875%): $319.23\nTotal Due: $3,916.23\nPayment Terms: Net 30",
    "schema": "invoice"
  }'
```

**Response:**
```json
{
  "success": true,
  "data": {
    "invoice_number": { "value": "2024-0892", "confidence": 0.99 },
    "date": { "value": "2024-03-15", "confidence": 0.98 },
    "vendor": { "value": "Acme Corporation", "confidence": 0.95 },
    "line_items": {
      "value": [
        { "description": "API Integration", "quantity": 1, "unit_price": 2500.00, "amount": 2500.00 },
        { "description": "Monthly Hosting", "quantity": 3, "unit_price": 199.00, "amount": 597.00 },
        { "description": "Premium Support", "quantity": 1, "unit_price": 500.00, "amount": 500.00 }
      ],
      "confidence": 0.96
    },
    "subtotal": { "value": 3597.00, "confidence": 0.99 },
    "tax": { "value": 319.23, "confidence": 0.98 },
    "total": { "value": 3916.23, "confidence": 0.99 },
    "payment_terms": { "value": "Net 30", "confidence": 0.97 }
  },
  "meta": {
    "processing_time_ms": 1243,
    "input_tokens": 312,
    "output_tokens": 489,
    "model": "claude-sonnet-4-20250514"
  }
}
```

## Examples

| Language | File | Description |
|----------|------|-------------|
| Python | [`python/extract_invoice.py`](python/extract_invoice.py) | Extract invoice data |
| Python | [`python/extract_resume.py`](python/extract_resume.py) | Parse a resume/CV |
| Python | [`python/extract_pdf.py`](python/extract_pdf.py) | Extract from a PDF file |
| Python | [`python/custom_schema.py`](python/custom_schema.py) | Use a custom extraction schema |
| Node.js | [`node/extract_invoice.js`](node/extract_invoice.js) | Extract invoice data |
| Node.js | [`node/extract_pdf.js`](node/extract_pdf.js) | Extract from a PDF file |
| Node.js | [`node/custom_schema.js`](node/custom_schema.js) | Use a custom extraction schema |
| cURL | [`curl/examples.sh`](curl/examples.sh) | Raw API call examples |

## Pre-built Schemas

ScoutExtract includes pre-built schemas for common document types. Just pass the schema name:

| Schema | Description | Fields |
|--------|-------------|--------|
| `invoice` | Invoices & bills | invoice_number, date, vendor, line_items, subtotal, tax, total |
| `receipt` | Purchase receipts | store_name, date, items, subtotal, tax, total, payment_method |
| `resume` | Resumes & CVs | name, email, phone, education, experience, skills |
| `contract` | Contracts & agreements | parties, effective_date, terms, obligations, signatures |

Or define your own — see [`python/custom_schema.py`](python/custom_schema.py) for examples.

## PDF & Image Support

Send documents as base64-encoded content:

```python
import base64, requests

with open("invoice.pdf", "rb") as f:
    pdf_b64 = base64.b64encode(f.read()).decode()

resp = requests.post("https://api.ramlabs.dev/v1/extract",
    headers={"Authorization": "Bearer YOUR_API_KEY"},
    json={
        "document": pdf_b64,
        "documentType": "pdf",
        "schema": "invoice"
    })
print(resp.json())
```

Supported formats: PDF, PNG, JPG, JPEG, WEBP, GIF, plain text.

## Pricing

| Plan | Extractions/month | Rate Limit | Price |
|------|-------------------|------------|-------|
| **Free** | 25 | 10 req/min | $0 |
| **Starter** | 1,000 | 60 req/min | $49/mo |
| **Pro** | 5,000 | 120 req/min | $199/mo |
| **Scale** | 25,000 | 300 req/min | $499/mo |

[Sign up free](https://extract.ramlabs.dev/dashboard) — no credit card required.

## Links

- [Documentation](https://extract.ramlabs.dev/docs)
- [API Reference](https://extract.ramlabs.dev/docs/api-reference)
- [Dashboard](https://extract.ramlabs.dev/dashboard)
- [Status & Health](https://api.ramlabs.dev/health)

## License

MIT

---

<p align="center">Built by <a href="https://ramlabs.dev">RamLabs</a></p>
