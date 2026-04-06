/**
 * ScoutExtract — Invoice Extraction Example (Node.js)
 * Extract structured data from an invoice in one API call.
 *
 * Usage: SCOUTEXTRACT_API_KEY=rex_... node extract_invoice.js
 */

const API_KEY = process.env.SCOUTEXTRACT_API_KEY || "YOUR_API_KEY";
const API_URL = "https://api.ramlabs.dev/v1/extract";

const invoiceText = `
INVOICE #INV-2024-0892

From: CloudStack Solutions Inc.
      456 Tech Boulevard, San Francisco, CA 94105

Bill To: Acme Corporation
         123 Business Ave, Suite 400
         New York, NY 10001

Date: March 15, 2024
Due Date: April 14, 2024

Description                Qty    Unit Price    Amount
---------------------------------------------------------
API Integration Service     1     $2,500.00    $2,500.00
Cloud Hosting (Monthly)     3       $199.00      $597.00
Premium Support Package     1       $500.00      $500.00

                                   Subtotal:  $3,597.00
                                   Tax (8.875%): $319.23
                                   Total Due: $3,916.23
`;

async function main() {
  const response = await fetch(API_URL, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${API_KEY}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      document: invoiceText,
      schema: "invoice",
    }),
  });

  const result = await response.json();

  if (result.success) {
    console.log("Extraction successful!\n");

    const { data, meta } = result;
    console.log(`Invoice #:  ${data.invoice_number.value}  (confidence: ${data.invoice_number.confidence})`);
    console.log(`Date:       ${data.date.value}  (confidence: ${data.date.confidence})`);
    console.log(`Vendor:     ${data.vendor.value}  (confidence: ${data.vendor.confidence})`);
    console.log(`Total:      $${data.total.value}  (confidence: ${data.total.confidence})`);

    console.log(`\nLine items:`);
    for (const item of data.line_items.value) {
      console.log(`  - ${item.description}: ${item.quantity} x $${item.unit_price} = $${item.amount}`);
    }

    console.log(`\nProcessing time: ${meta.processing_time_ms}ms`);
    console.log(`Tokens used: ${meta.input_tokens} in / ${meta.output_tokens} out`);
  } else {
    console.error(`Error: ${result.error} — ${result.message}`);
  }
}

main().catch(console.error);
