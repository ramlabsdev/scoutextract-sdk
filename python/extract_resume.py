"""
ScoutExtract — Resume/CV Extraction Example
Parse a resume into structured data with one API call.

Setup: pip install requests
Usage: SCOUTEXTRACT_API_KEY=rex_... python extract_resume.py
"""

import os
import json
import requests

API_KEY = os.environ.get("SCOUTEXTRACT_API_KEY", "YOUR_API_KEY")
API_URL = "https://api.ramlabs.dev/v1/extract"

resume_text = """
SARAH CHEN
Senior Software Engineer

Email: sarah.chen@email.com
Phone: (415) 555-0142
Location: San Francisco, CA
LinkedIn: linkedin.com/in/sarahchen
GitHub: github.com/sarahchen

SUMMARY
Full-stack engineer with 7+ years of experience building scalable web applications.
Specialized in TypeScript, React, and distributed systems. Led teams of 5-8 engineers.

EXPERIENCE

Senior Software Engineer — Stripe (2021 - Present)
- Architected payment processing pipeline handling 10M+ transactions/day
- Led migration from monolith to microservices, reducing deploy times by 80%
- Mentored 4 junior engineers through structured onboarding program

Software Engineer — Airbnb (2018 - 2021)
- Built real-time pricing engine using ML models, increasing revenue by 12%
- Developed internal tooling used by 200+ engineers daily
- Contributed to open-source React component library (15k+ GitHub stars)

Junior Developer — Startup XYZ (2016 - 2018)
- Full-stack development with Node.js and React
- Implemented CI/CD pipeline reducing deployment errors by 60%

EDUCATION

B.S. Computer Science — Stanford University (2016)
GPA: 3.8/4.0 | Dean's List

SKILLS
Languages: TypeScript, Python, Go, Rust, SQL
Frameworks: React, Next.js, Node.js, FastAPI, Django
Infrastructure: AWS, GCP, Kubernetes, Docker, Terraform
Databases: PostgreSQL, Redis, DynamoDB, Elasticsearch
"""

response = requests.post(
    API_URL,
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    },
    json={
        "document": resume_text,
        "schema": "resume",
    },
)

result = response.json()

if result.get("success"):
    data = result["data"]

    print(f"Name:     {data['name']['value']}  (confidence: {data['name']['confidence']})")
    print(f"Email:    {data['email']['value']}  (confidence: {data['email']['confidence']})")
    print(f"Phone:    {data['phone']['value']}  (confidence: {data['phone']['confidence']})")

    print(f"\nExperience ({len(data['experience']['value'])} positions):")
    for exp in data["experience"]["value"]:
        title = exp.get("title", exp.get("role", "N/A"))
        company = exp.get("company", "N/A")
        period = exp.get("period", exp.get("dates", "N/A"))
        print(f"  - {title} at {company} ({period})")

    print(f"\nEducation:")
    for edu in data["education"]["value"]:
        degree = edu.get("degree", "N/A")
        school = edu.get("institution", edu.get("school", "N/A"))
        print(f"  - {degree} — {school}")

    print(f"\nSkills: {', '.join(data['skills']['value'][:10])}")
    print(f"\nProcessing time: {result['meta']['processing_time_ms']}ms")
else:
    print(f"Error: {result.get('error')} — {result.get('message')}")
