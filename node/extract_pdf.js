/**
 * ScoutExtract — PDF Extraction Example (Node.js)
 * Extract structured data from a PDF file.
 *
 * Usage: SCOUTEXTRACT_API_KEY=rex_... node extract_pdf.js invoice.pdf [schema]
 */

import { readFileSync } from "node:fs";

const API_KEY = process.env.SCOUTEXTRACT_API_KEY || "YOUR_API_KEY";
const API_URL = "https://api.ramlabs.dev/v1/extract";

async function extractFromPdf(filePath, schema = "invoice") {
  // Read and base64-encode the PDF
  const pdfBuffer = readFileSync(filePath);
  const pdfBase64 = pdfBuffer.toString("base64");

  console.log(`Sending ${filePath} (${pdfBase64.length} bytes encoded)...`);

  const response = await fetch(API_URL, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${API_KEY}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      document: pdfBase64,
      documentType: "pdf",
      schema,
    }),
  });

  const result = await response.json();

  if (result.success) {
    console.log("\nExtraction successful!");
    console.log(JSON.stringify(result.data, null, 2));
    console.log(`\nProcessing time: ${result.meta.processing_time_ms}ms`);
  } else {
    console.error(`Error: ${result.error} — ${result.message}`);
  }

  return result;
}

// CLI usage
const filePath = process.argv[2];
const schema = process.argv[3] || "invoice";

if (!filePath) {
  console.log("Usage: node extract_pdf.js <file.pdf> [schema]");
  console.log("  schema: invoice, receipt, resume, contract (default: invoice)");
  process.exit(1);
}

extractFromPdf(filePath, schema).catch(console.error);
