"""
Illustrative sample data for the Server Box flagship launch website.

Replace these values with verified Server Box hardware SKUs, pricing,
warranty terms, delivery schedules, certifications, and contact info
before production launch.
"""

MODELS = [
    {
        "id": "s1-compact",
        "sku": "SB-S1-1U",
        "name": "Server Box S1 Compact",
        "tier": "1U Rackmount",
        "short_label": "S1 Compact",
        "rack_units": 1,
        "tagline": "Quiet, short-depth 1U compute for branch apps, routing, and edge clusters.",
        "workload": "Business Applications",
        "workloads": ["Business Applications", "Development", "Virtualization"],
        "image": "/static/images/serverbox/model-s1-1u.jpg",
        "image_alt": "Server Box S1 Compact 1U matte-graphite rackmount server",
        "pricing_mode": "instant",
        "base_price": 2490,
        "price_display": "$2,490",
        "lead_time": "2–3 business days (sample)",
        "stock_label": "In stock (sample)",
        "summary": {
            "processor": "AMD EPYC 4344P (8C / 16T, 3.8 GHz)",
            "memory": "32 GB – 128 GB ECC DDR5-4800",
            "storage": "4 × 2.5\" Hot-Swap NVMe / SATA + 2 × M.2 boot",
            "networking": "2 × 10GbE RJ45 + 1 × 1GbE IPMI",
            "form_factor": "1U Rackmount (19.5\" depth)",
            "power": "400W Platinum (500W Redundant opt.)",
            "expansion": "1 × PCIe 5.0 x16 Low-Profile",
            "management": "BMC / IPMI 2.0 HTML5 KVM · TPM 2.0",
            "workload": "Business apps, routing, CI runners",
        },
        "metrics": {"base_cores": 8, "max_ram_gb": 128, "base_watts": 145, "max_bays": 4},
        "config": {
            "cpu": [
                {"id": "epyc-8c", "label": "AMD EPYC 4344P (8C / 16T)", "delta": 0, "watts": 0, "cores": 8},
                {"id": "epyc-12c", "label": "AMD EPYC 4464P (12C / 24T)", "delta": 290, "watts": 25, "cores": 12},
                {"id": "epyc-16c", "label": "AMD EPYC 4584PX (16C / 32T)", "delta": 640, "watts": 45, "cores": 16},
            ],
            "ram": [
                {"id": "32g", "label": "32 GB ECC DDR5-4800", "delta": 0, "watts": 10},
                {"id": "64g", "label": "64 GB ECC DDR5-4800", "delta": 260, "watts": 16},
                {"id": "128g", "label": "128 GB ECC DDR5-4800", "delta": 620, "watts": 28},
            ],
            "storage": [
                {"id": "2x192", "label": "2 × 1.92 TB U.2 NVMe SSD (RAID 1)", "delta": 0, "watts": 22},
                {"id": "4x192", "label": "4 × 1.92 TB U.2 NVMe SSD", "delta": 720, "watts": 44},
                {"id": "4x384", "label": "4 × 3.84 TB U.2 NVMe SSD", "delta": 1840, "watts": 48},
            ],
            "network": [
                {"id": "10g", "label": "Onboard 2 × 10GbE RJ45", "delta": 0, "watts": 0},
                {"id": "25g", "label": "Add Dual 25GbE SFP28 Card", "delta": 310, "watts": 15},
            ],
            "psu": [
                {"id": "400w", "label": "Single 400W Platinum PSU", "delta": 0, "watts": 0},
                {"id": "500r", "label": "Dual 500W Platinum Redundant", "delta": 280, "watts": 12},
            ],
        },
        "compat_rules": [
            {
                "when": {"storage": ["4x384"], "psu": ["400w"]},
                "severity": "warning",
                "message": "Four 3.84 TB NVMe drives in production are recommended with Dual 500W Redundant PSUs.",
                "fix_field": "psu",
                "fix_value": "500r",
                "fix_label": "Upgrade to Dual 500W",
            }
        ],
    },
    {
        "id": "s2-core",
        "sku": "SB-S2-2U",
        "name": "Server Box S2 Core",
        "tier": "2U Flagship",
        "short_label": "S2 Core (Flagship)",
        "rack_units": 2,
        "tagline": "Flagship dual-socket 2U chassis engineered for virtualization, databases, and hybrid storage.",
        "workload": "Virtualization",
        "workloads": ["Virtualization", "Business Applications", "Development", "Storage"],
        "image": "/static/images/serverbox/sb-s2-hero.jpg",
        "image_alt": "Server Box S2 Core flagship 2U enterprise rackmount server",
        "pricing_mode": "instant",
        "base_price": 7890,
        "price_display": "$7,890",
        "lead_time": "3–5 business days (sample)",
        "stock_label": "In stock · Flagship (sample)",
        "summary": {
            "processor": "Dual AMD EPYC 9354 (64C / 128T total)",
            "memory": "128 GB – 1.5 TB ECC DDR5-4800 RDIMM",
            "storage": "12 × 3.5\"/2.5\" Hybrid (4× NVMe) + 2× Rear OS NVMe",
            "networking": "2 × 25GbE SFP28 OCP 3.0 + 1 × 1GbE IPMI",
            "form_factor": "2U Rackmount (29.0\" depth)",
            "power": "Dual 1200W Titanium Redundant (1600W opt.)",
            "expansion": "8 × Horizontal PCIe slot bays (4× PCIe 5.0 x16 standard)",
            "management": "OpenBMC / Redfish + HTML5 KVM · TPM 2.0",
            "workload": "Virtualization clusters, ERP, SQL, Dev",
        },
        "metrics": {"base_cores": 64, "max_ram_gb": 1536, "base_watts": 410, "max_bays": 14},
        "config": {
            "cpu": [
                {"id": "2x9354", "label": "Dual AMD EPYC 9354 (64C / 128T)", "delta": 0, "watts": 0, "cores": 64},
                {"id": "2x9454", "label": "Dual AMD EPYC 9454 (96C / 192T)", "delta": 2650, "watts": 60, "cores": 96},
                {"id": "2x9554", "label": "Dual AMD EPYC 9554 (128C / 256T)", "delta": 5490, "watts": 140, "cores": 128},
            ],
            "ram": [
                {"id": "128g", "label": "128 GB (8×16 GB) ECC DDR5 RDIMM", "delta": 0, "watts": 36},
                {"id": "256g", "label": "256 GB (8×32 GB) ECC DDR5 RDIMM", "delta": 980, "watts": 48},
                {"id": "512g", "label": "512 GB (16×32 GB) ECC DDR5 RDIMM", "delta": 2490, "watts": 84},
                {"id": "1tb", "label": "1 TB (16×64 GB) ECC DDR5 RDIMM", "delta": 5990, "watts": 112},
            ],
            "storage": [
                {"id": "4x384", "label": "4 × 3.84 TB Enterprise U.2 NVMe", "delta": 0, "watts": 44},
                {"id": "hybrid", "label": "4 × 3.84 TB NVMe + 6 × 12 TB SAS HDD", "delta": 1950, "watts": 98},
                {"id": "12x20", "label": "12 × 20 TB Enterprise HDD (240 TB raw)", "delta": 4680, "watts": 118},
            ],
            "network": [
                {"id": "25g", "label": "Dual 25GbE SFP28 OCP 3.0 (Included)", "delta": 0, "watts": 0},
                {"id": "100g", "label": "Dual 100GbE QSFP28 OCP 3.0", "delta": 820, "watts": 24},
            ],
            "psu": [
                {"id": "1200t", "label": "Dual 1200W Titanium Redundant", "delta": 0, "watts": 0},
                {"id": "1600t", "label": "Dual 1600W Titanium Redundant", "delta": 340, "watts": 10},
            ],
        },
        "compat_rules": [
            {
                "when": {"cpu": ["2x9554"], "psu": ["1200t"]},
                "severity": "warning",
                "message": "Dual 128-core EPYC 9554 processors are recommended with Dual 1600W Titanium PSUs to preserve N+1 redundancy headroom.",
                "fix_field": "psu",
                "fix_value": "1600t",
                "fix_label": "Upgrade to Dual 1600W",
            }
        ],
    },
    {
        "id": "s4-vault",
        "sku": "SB-S4-4U",
        "name": "Server Box S4 Vault",
        "tier": "4U Storage",
        "short_label": "S4 Vault",
        "rack_units": 4,
        "tagline": "24-bay 4U enterprise storage and backup chassis built for ZFS, TrueNAS, and Ceph.",
        "workload": "Storage",
        "workloads": ["Storage", "Backup"],
        "image": "/static/images/serverbox/model-s4-storage.jpg",
        "image_alt": "Server Box S4 Vault 4U 24-bay enterprise storage server",
        "pricing_mode": "instant",
        "base_price": 6490,
        "price_display": "$6,490",
        "lead_time": "4–6 business days (sample)",
        "stock_label": "In stock (sample)",
        "summary": {
            "processor": "AMD EPYC 8224P (24C / 48T, low-power)",
            "memory": "64 GB – 512 GB ECC DDR5-4800 RDIMM",
            "storage": "24 × 3.5\" SAS/SATA + 2 × Rear NVMe cache",
            "networking": "2 × 25GbE SFP28 OCP 3.0 + 1 × 1GbE IPMI",
            "form_factor": "4U Rackmount (27.0\" depth)",
            "power": "Dual 1200W Platinum Redundant",
            "expansion": "4 × PCIe 5.0 x16 (JBOD expander ready)",
            "management": "BMC / IPMI 2.0 HTML5 KVM · Drive Locate LEDs",
            "workload": "Primary NAS, S3 object, immutable backup",
        },
        "metrics": {"base_cores": 24, "max_ram_gb": 512, "base_watts": 360, "max_bays": 26},
        "config": {
            "cpu": [
                {"id": "8224p", "label": "AMD EPYC 8224P (24C / 48T)", "delta": 0, "watts": 0, "cores": 24},
                {"id": "8324p", "label": "AMD EPYC 8324P (32C / 64T)", "delta": 640, "watts": 0, "cores": 32},
            ],
            "ram": [
                {"id": "64g", "label": "64 GB ECC DDR5 RDIMM", "delta": 0, "watts": 18},
                {"id": "128g", "label": "128 GB ECC DDR5 RDIMM (ZFS optimal)", "delta": 480, "watts": 32},
                {"id": "256g", "label": "256 GB ECC DDR5 RDIMM", "delta": 1220, "watts": 54},
            ],
            "storage": [
                {"id": "12x16", "label": "12 × 16 TB SATA HDD (192 TB raw)", "delta": 0, "watts": 96},
                {"id": "24x16", "label": "24 × 16 TB SATA HDD (384 TB raw)", "delta": 4380, "watts": 192},
                {"id": "24x22", "label": "24 × 22 TB SAS HDD (528 TB raw)", "delta": 7850, "watts": 216},
            ],
            "network": [
                {"id": "25g", "label": "Dual 25GbE SFP28 OCP 3.0", "delta": 0, "watts": 0},
                {"id": "100g", "label": "Dual 100GbE QSFP28 OCP 3.0", "delta": 820, "watts": 24},
            ],
            "psu": [
                {"id": "1200p", "label": "Dual 1200W Platinum Redundant", "delta": 0, "watts": 0},
            ],
        },
        "compat_rules": [
            {
                "when": {"storage": ["24x16", "24x22"], "ram": ["64g"]},
                "severity": "warning",
                "message": "Pools above 300 TB raw run smoother scrubs and snapshots with 128 GB+ ECC RAM.",
                "fix_field": "ram",
                "fix_value": "128g",
                "fix_label": "Upgrade to 128 GB RAM",
            }
        ],
    },
    {
        "id": "g4-compute",
        "sku": "SB-G4-AI",
        "name": "Server Box G4 Compute",
        "tier": "4U AI / GPU",
        "short_label": "G4 Compute",
        "rack_units": 4,
        "tagline": "Air-cooled 4U multi-GPU platform built for private LLM inference, RAG, and vision AI.",
        "workload": "AI Workloads",
        "workloads": ["AI Workloads", "Development", "Virtualization"],
        "image": "/static/images/serverbox/model-g4-gpu.jpg",
        "image_alt": "Server Box G4 Compute 4U GPU server chassis",
        "pricing_mode": "quote",
        "base_price": 16800,
        "price_display": "Est. $16,800+",
        "lead_time": "10–15 business days (sample)",
        "stock_label": "Build to order (sample)",
        "summary": {
            "processor": "Dual AMD EPYC 9254 (48C total) + 2–4 GPUs",
            "memory": "256 GB – 1.5 TB ECC DDR5-4800 RDIMM",
            "storage": "8 × 2.5\" Hot-Swap NVMe U.2 + 2 × M.2 OS",
            "networking": "2 × 25GbE SFP28 (100GbE RoCE opt.) + IPMI",
            "form_factor": "4U Rackmount (31.0\" depth)",
            "power": "Dual 2400W / 3200W Titanium (208–240V req.)",
            "expansion": "4 × Dual-Slot PCIe 5.0 x16 GPU Bays",
            "management": "OpenBMC + GPU thermal / ECC telemetry",
            "workload": "Private LLM inference, vision, simulation",
        },
        "metrics": {"base_cores": 48, "max_ram_gb": 1536, "base_watts": 920, "max_bays": 8},
        "config": {
            "gpu": [
                {"id": "2xl4", "label": "2 × NVIDIA L4 (48 GB total VRAM)", "delta": 0, "watts": 144},
                {"id": "2xl40s", "label": "2 × NVIDIA L40S (96 GB total VRAM)", "delta": 9800, "watts": 700},
                {"id": "4xl40s", "label": "4 × NVIDIA L40S (192 GB total VRAM)", "delta": 21200, "watts": 1400},
            ],
            "cpu": [
                {"id": "2x9254", "label": "Dual AMD EPYC 9254 (48C / 96T)", "delta": 0, "watts": 0, "cores": 48},
                {"id": "2x9354", "label": "Dual AMD EPYC 9354 (64C / 128T)", "delta": 1450, "watts": 40, "cores": 64},
            ],
            "ram": [
                {"id": "256g", "label": "256 GB ECC DDR5 RDIMM", "delta": 0, "watts": 48},
                {"id": "512g", "label": "512 GB ECC DDR5 RDIMM", "delta": 1490, "watts": 72},
                {"id": "1tb", "label": "1 TB ECC DDR5 RDIMM", "delta": 4300, "watts": 110},
            ],
            "storage": [
                {"id": "4x384", "label": "4 × 3.84 TB U.2 NVMe (15.3 TB raw)", "delta": 0, "watts": 44},
                {"id": "8x384", "label": "8 × 3.84 TB U.2 NVMe (30.7 TB raw)", "delta": 2480, "watts": 88},
            ],
            "psu": [
                {"id": "2400t", "label": "Dual 2400W Titanium (208–240V)", "delta": 0, "watts": 0},
                {"id": "3200t", "label": "Dual 3200W Titanium (208–240V)", "delta": 620, "watts": 15},
            ],
        },
        "compat_rules": [
            {
                "when": {"gpu": ["4xl40s"], "psu": ["2400t"]},
                "severity": "error",
                "message": "Four L40S GPUs (1,400W GPU load) require Dual 3200W Titanium PSUs for safe thermal headroom and redundancy.",
                "fix_field": "psu",
                "fix_value": "3200t",
                "fix_label": "Switch to Dual 3200W",
            }
        ],
    },
    {
        "id": "t1-studio",
        "sku": "SB-T1-TW",
        "name": "Server Box T1 Studio",
        "tier": "Mid-Tower",
        "short_label": "T1 Studio",
        "rack_units": 0,
        "tagline": "Whisper-quiet 28 dBA ECC tower server built for studios and offices without a rack.",
        "workload": "Business Applications",
        "workloads": ["Business Applications", "Backup", "Development"],
        "image": "/static/images/serverbox/model-t1-tower.jpg",
        "image_alt": "Server Box T1 Studio quiet matte-graphite mid-tower server",
        "pricing_mode": "instant",
        "base_price": 1890,
        "price_display": "$1,890",
        "lead_time": "2 business days (sample)",
        "stock_label": "In stock (sample)",
        "summary": {
            "processor": "Intel Xeon E-2436 (6C / 12T, 2.9 GHz)",
            "memory": "32 GB – 128 GB ECC DDR5-4800 UDIMM",
            "storage": "4 × 3.5\"/2.5\" Quiet Bays + 2 × M.2 NVMe",
            "networking": "2 × 2.5GbE RJ45 + 1 × 1GbE IPMI",
            "form_factor": "Mid-Tower (24–29 dBA office quiet)",
            "power": "500W Gold Quiet Fixed PSU (110–240V)",
            "expansion": "2 × PCIe Full-Height Expansion Slots",
            "management": "BMC / IPMI 2.0 HTML5 KVM · Lockable Door",
            "workload": "Small offices, accounting, CAD vault, DR",
        },
        "metrics": {"base_cores": 6, "max_ram_gb": 128, "base_watts": 95, "max_bays": 6},
        "config": {
            "cpu": [
                {"id": "e2436", "label": "Intel Xeon E-2436 (6C / 12T)", "delta": 0, "watts": 0, "cores": 6},
                {"id": "e2468", "label": "Intel Xeon E-2468 (8C / 16T)", "delta": 320, "watts": 15, "cores": 8},
            ],
            "ram": [
                {"id": "32g", "label": "32 GB ECC DDR5-4800", "delta": 0, "watts": 10},
                {"id": "64g", "label": "64 GB ECC DDR5-4800", "delta": 260, "watts": 16},
                {"id": "128g", "label": "128 GB ECC DDR5-4800", "delta": 620, "watts": 28},
            ],
            "storage": [
                {"id": "2x4h", "label": "2 × 4 TB SATA HDD (RAID 1)", "delta": 0, "watts": 16},
                {"id": "4x8h", "label": "4 × 8 TB SATA HDD (32 TB raw)", "delta": 720, "watts": 32},
                {"id": "2x192s", "label": "2 × 1.92 TB Enterprise SATA SSD", "delta": 490, "watts": 12},
            ],
            "network": [
                {"id": "25gbe", "label": "Onboard Dual 2.5GbE RJ45", "delta": 0, "watts": 0},
                {"id": "10g", "label": "Add Dual 10GbE RJ45 Card", "delta": 240, "watts": 12},
            ],
            "psu": [
                {"id": "500q", "label": "500W Gold Quiet Fixed PSU", "delta": 0, "watts": 0},
            ],
        },
        "compat_rules": [],
    },
]

DEPLOYMENT_OPTIONS = [
    {"id": "ship", "label": "Ship Crated to Your Facility", "delta": 0, "monthly_per_u": 0, "note": "Rail kit, power cords, and QA log included"},
    {"id": "colo", "label": "Host in Server Box Colocation", "delta": 150, "monthly_per_u": 145, "note": "Sample est.: A/B power + 1 Gbps + private IPMI VPN"},
    {"id": "managed", "label": "Managed Bare-Metal Hosting", "delta": 350, "monthly_per_u": 265, "note": "Sample est.: Monitoring, patching, 2 TB backup"},
]

WARRANTY_OPTIONS = [
    {"id": "std-3", "label": "3-Year Standard Return-to-Base", "delta": 0, "note": "Included sample coverage"},
    {"id": "pro-3", "label": "3-Year Pro NBD Advance Replacement", "delta": 390, "note": "24/7 critical phone line (sample)"},
    {"id": "mc-5", "label": "5-Year Mission Critical 4-Hr Onsite", "delta": 1290, "note": "Metro hub target SLA (sample)"},
]

SOLUTIONS = [
    {
        "id": "business-apps",
        "title": "Business Applications",
        "eyebrow": "ERP · SQL · CRM · Office File Services",
        "model_id": "t1-studio",
        "model_label": "T1 Studio / S1 Compact",
        "summary": "Predictable, low-noise compute for accounting systems, customer databases, and local CAD vaults without desktop hardware compromises.",
        "detail": "ECC memory prevents silent corruption on financial records, while remote IPMI lets IT maintain branch systems without traveling onsite.",
        "image": "/static/images/serverbox/model-t1-tower.jpg",
    },
    {
        "id": "virtualization",
        "title": "Virtualization",
        "eyebrow": "Proxmox VE · VMware ESXi · Hyper-V",
        "model_id": "s2-core",
        "model_label": "3 × S2 Core Cluster",
        "summary": "Consolidate scattered physical hosts into balanced 3-node clusters with live migration, dual 25GbE uplinks, and up to 1.5 TB ECC RAM per node.",
        "detail": "Direct-attached NVMe bays and open Redfish management avoid vendor lock-in while simplifying host replacement and capacity planning.",
        "image": "/static/images/serverbox/sb-s2-hero.jpg",
    },
    {
        "id": "storage",
        "title": "Storage",
        "eyebrow": "ZFS · TrueNAS · Ceph · S3 Object",
        "model_id": "s4-vault",
        "model_label": "S4 Vault (24-Bay)",
        "summary": "Scale to 528 TB raw in a single 4U enclosure with IT-mode HBA pass-through, rear mirrored OS drives, and optional NVMe cache.",
        "detail": "Ideal for engineering teams, media post-production, and multi-terabyte internal archives where cloud egress fees add up quickly.",
        "image": "/static/images/serverbox/model-s4-storage.jpg",
    },
    {
        "id": "development",
        "title": "Development",
        "eyebrow": "CI/CD · Staging Clusters · Container Registries",
        "model_id": "s1-compact",
        "model_label": "S1 Compact / S2 Core",
        "summary": "Dedicated high-clock compute for fast build pipelines, self-hosted runners, and isolated test environments with flat monthly budgets.",
        "detail": "Run heavy Docker builds, integration test databases, and internal package caches right beside your engineering network.",
        "image": "/static/images/serverbox/model-s1-1u.jpg",
    },
    {
        "id": "backup",
        "title": "Backup",
        "eyebrow": "3-2-1 Strategy · Immutable Repos · DR",
        "model_id": "s4-vault",
        "model_label": "S4 Vault / T1 Studio Pair",
        "summary": "Isolate recovery copies from production networks using hardened Linux repositories or Proxmox Backup Server with off-site colocation replication.",
        "detail": "Keeping a local air-gapped vault enables multi-terabyte LAN restores in minutes while a colocated replica protects against site loss.",
        "image": "/static/images/serverbox/sb-detail-storage.jpg",
    },
    {
        "id": "ai-workloads",
        "title": "AI Workloads",
        "eyebrow": "Private LLM Inference · RAG · Vision",
        "model_id": "g4-compute",
        "model_label": "G4 Compute (4U GPU)",
        "summary": "Air-cooled PCIe 5.0 GPU architecture supporting up to 4 × 48 GB accelerators (192 GB total VRAM) for private inference and batch jobs.",
        "detail": "Throughput depends on model size, quantization, and concurrency—our engineers help size VRAM and cooling headroom realistically before quoting.",
        "image": "/static/images/serverbox/model-g4-gpu.jpg",
    },
]

FAQS = [
    {
        "q": "Are prices, lead times, and specs on this page final?",
        "a": "No. Every dollar amount, stock lead time, warranty rate, serial lookup record, and contact detail shown here is clearly labeled illustrative sample data. A formal written quote confirms live component pricing, availability, and freight.",
    },
    {
        "q": "Do you support Purchase Orders (Net-30) and multi-unit discounts?",
        "a": "In our sample commercial workflow, qualified businesses, schools, and agencies can request Net-30 invoicing via Purchase Order or standard ACH/card/wire payment. Volume discounts apply on 3+ node cluster quotes.",
    },
    {
        "q": "How is the server tested before it ships?",
        "a": "Every Server Box chassis completes a 24–72 hour burn-in check covering MemTest86 ECC verification, sustained thermal fan curves, dual-PSU failover tests, and SMART drive baselines. A printed QA sheet and bay serial map ship inside the box.",
    },
    {
        "q": "Will Server Box run on standard 110–120V office outlets?",
        "a": "T1 Studio, S1 Compact, and standard S2 Core configurations run on 100–240V AC circuits. High-wattage builds such as G4 Compute (multi-GPU) and dual 1600W S2 upgrades require 208–240V rack PDUs for full redundant output.",
    },
    {
        "q": "Can I upgrade drives, RAM, or PCIe cards later without voiding warranty?",
        "a": "Yes. Field upgrades do not void the chassis warranty. Original serial-tagged Server Box components remain covered, while third-party add-on parts follow their respective manufacturer warranties.",
    },
    {
        "q": "What if I prefer not to house servers in my own office?",
        "a": "Select Colocation or Managed Bare-Metal Hosting inside the configurator. We rack, wire dual A/B power feeds, isolate the IPMI management port behind VPN, and hand off access remotely on turn-up day.",
    },
    {
        "q": "How does Next-Business-Day (NBD) replacement work?",
        "a": "Under the sample Pro 3-Year NBD plan, once support verifies a hardware fault via IPMI or SMART log before 3 PM local hub time, a replacement part ships express next business day with a prepaid return label.",
    },
]

SAMPLE_WARRANTY_RECORDS = {
    "SB-S2-001": {
        "serial": "SB-S2-001",
        "model": "Server Box S2 Core",
        "plan": "3-Year Pro NBD Advance Replacement",
        "status": "Active",
        "window": "2025-05-12 → 2028-05-12",
        "qa": "Passed 48h thermal & MemTest86 soak (QA-88412)",
    },
    "SB-S4-042": {
        "serial": "SB-S4-042",
        "model": "Server Box S4 Vault",
        "plan": "5-Year Mission Critical 4-Hr Onsite",
        "status": "Active",
        "window": "2025-09-04 → 2030-09-04",
        "qa": "Passed 48h 24-bay surface scan (QA-91008)",
    },
    "SB-G4-019": {
        "serial": "SB-G4-019",
        "model": "Server Box G4 Compute",
        "plan": "3-Year Pro NBD Advance Replacement",
        "status": "Active",
        "window": "2026-10-20 → 2029-10-20",
        "qa": "Passed 48h multi-GPU thermal check (QA-94512)",
    },
    "SB-T1-088": {
        "serial": "SB-T1-088",
        "model": "Server Box T1 Studio",
        "plan": "3-Year Standard Return-to-Base",
        "status": "Expired",
        "window": "2023-06-11 → 2026-06-11",
        "qa": "Passed 24h quiet acoustic soak (QA-54109)",
    },
}
