# Server Box Website

Commercial web application for **Server Box** — enterprise server hardware, configuration, colocation, and infrastructure services.

> **Sample Data Notice:** All product specifications, pricing, lead times, customer stories, RMA records, and contact addresses in this repository are realistic sample data for demonstration purposes.

## Stack

- **Backend:** Python / Flask 3.0.3
- **Frontend:** Semantic HTML5 (Jinja2), modular CSS design system, vanilla ES6 JavaScript
- **Zero external CDN dependencies** so the application renders cleanly offline.

## Local Development

Using the workspace virtual environment:

```bash
cd server-box
../venv/bin/python app.py
```

The site runs on `http://127.0.0.1:5001` by default (override with the `PORT` environment variable).

## Key Routes

- `/` — Homepage
- `/catalog` — Searchable, filterable, sortable server catalog (Grid & Table views)
- `/servers/<slug>` — Product detail with live configurator, compatibility checks, and interactive front/rear diagrams
- `/compare` — Side-by-side comparison matrix for up to 4 servers
- `/solutions` — Workload architectures (Virtualization, AI, Storage, Backup, Business Apps) & Hosting/Colocation
- `/support` — Documentation library, Warranty SLA matrix, Sample RMA lookup, and FAQ
- `/company` — About Server Box, Build & QA pipeline, and infrastructure hubs
- `/contact` — Sales, quote, colocation, and support inquiry forms with validation
- `/quote` — Multi-item quote bag and Purchase Order / formal quote submission

## Sample Test Serials (Support RMA Lookup)

- `SB-R240-001` — Active 3-Year Pro NBD warranty
- `SB-S424-042` — Active 5-Year Mission Critical warranty
- `SB-G420-019` — Build-to-order unit with recent burn-in certificate
- `SB-T100-088` — Expired Standard warranty (eligible for renewal)
