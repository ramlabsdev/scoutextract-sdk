/**
 * ScoutExtract — Custom Schema Example (Node.js)
 * Define your own extraction schema for any document type.
 *
 * Usage: SCOUTEXTRACT_API_KEY=rex_... node custom_schema.js
 */

const API_KEY = process.env.SCOUTEXTRACT_API_KEY || "YOUR_API_KEY";
const API_URL = "https://api.ramlabs.dev/v1/extract";

// Example: Extract data from a job posting
const jobPosting = `
Senior Backend Engineer — Remote (US/EU)
Company: DataFlow Inc.

About Us:
DataFlow is a Series B startup ($45M raised) building the next generation of
real-time data pipeline infrastructure. 150+ employees across 12 countries.

Role:
We're looking for a Senior Backend Engineer to join our Core Platform team.
You'll design and build distributed systems processing 2M+ events/second.

Requirements:
- 5+ years backend development (Go, Rust, or Java)
- Experience with distributed systems (Kafka, gRPC, etcd)
- Strong understanding of database internals (PostgreSQL, ClickHouse)
- Previous experience at scale (1M+ requests/day)

Nice to Have:
- Open source contributions
- Experience with Kubernetes operators
- Background in data engineering

Compensation:
- Salary: $180,000 - $240,000/year
- Equity: 0.05% - 0.15%
- Benefits: Health, dental, vision, 401k match, unlimited PTO
- Remote-first with optional co-working stipend ($500/mo)

How to Apply:
Send your resume to careers@dataflow.io
`;

// Define a schema matching what you want to extract
const customSchema = {
  job_title: { type: "string", description: "Job title" },
  company: { type: "string", description: "Company name" },
  remote: { type: "boolean", description: "Whether remote work is available" },
  salary_min: { type: "number", description: "Minimum salary in USD" },
  salary_max: { type: "number", description: "Maximum salary in USD" },
  experience_years: { type: "number", description: "Minimum years of experience required" },
  required_skills: {
    type: "array",
    description: "List of required technical skills",
    items: { type: "string" },
  },
  benefits: {
    type: "array",
    description: "List of benefits offered",
    items: { type: "string" },
  },
  company_stage: { type: "string", description: "Company funding stage" },
  team_size: { type: "number", description: "Total number of employees" },
  apply_email: { type: "string", description: "Email to send applications to" },
};

async function main() {
  const response = await fetch(API_URL, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${API_KEY}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      document: jobPosting,
      schema: customSchema,
    }),
  });

  const result = await response.json();

  if (result.success) {
    console.log("Custom extraction successful!\n");
    console.log(JSON.stringify(result.data, null, 2));
    console.log(`\nProcessing time: ${result.meta.processing_time_ms}ms`);
  } else {
    console.error(`Error: ${result.error} — ${result.message}`);
  }
}

main().catch(console.error);
