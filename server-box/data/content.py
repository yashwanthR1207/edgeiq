"""
Solutions, documentation library, warranty SLA tiers, FAQs,
company profile, sample customer stories, and sample RMA records.

NOTE: All customer names, stories, metrics, addresses, and RMA records
are realistic sample data clearly labeled as such in the UI.
"""

SOLUTIONS = [
    {
        "id": "virtualization",
        "title": "Virtualization & Private Cloud",
        "eyebrow": "Proxmox VE · VMware ESXi · Hyper-V",
        "summary": "Consolidate dozens of application servers onto predictable 3-node clusters with live migration, shared NVMe pools, and zero per-core cloud surprise bills.",
        "diagram_type": "virtualization",
        "when_onprem": "Choose on-prem or colocation virtualization when your team runs steady 24/7 VMs, wants full control over hypervisor licensing, or pays steadily rising egress and memory fees in public cloud.",
        "recommended_slugs": ["sb-r140-core", "sb-r240-flex", "sb-r260-dense"],
        "tiers": [
            {"tier": "Starter Cluster", "setup": "3 × SB-R140 Core + dual 10GbE switch", "capacity": "48 cores · 384 GB RAM · ~24–40 VMs", "est": "From $13,900 sample"},
            {"tier": "Production HA", "setup": "3 × SB-R240 Flex + 25GbE redundant fabric", "capacity": "192 cores · 768 GB RAM · ~60–120 VMs", "est": "From $26,800 sample"},
            {"tier": "All-Flash Private Cloud", "setup": "3 × SB-R260 Dense + 100GbE Ceph/vSAN", "capacity": "192 cores · 1.5 TB RAM · High IOPS", "est": "From $43,500 sample"},
        ],
        "glossary_terms": ["ECC", "Redundant PSU", "SFP+ / SFP28"],
    },
    {
        "id": "ai",
        "title": "AI & Inference Workloads",
        "eyebrow": "Private LLM · RAG · Computer Vision",
        "summary": "Run inference, document embedding pipelines, and vision models on dedicated GPUs inside your security perimeter with fixed monthly infrastructure costs.",
        "diagram_type": "ai",
        "when_onprem": "Dedicated GPU hardware pays off when you process regulated documents, run continuous inference queues, or need deterministic latency without API rate limits or per-token volatility.",
        "recommended_slugs": ["sb-g420-inference", "sb-r240-flex"],
        "tiers": [
            {"tier": "Edge Vision / Small LLM", "setup": "SB-G420 w/ 2 × NVIDIA L4 (48 GB VRAM)", "capacity": "7B–32B quantized models & RTSP streams", "est": "Est. $16,800 sample"},
            {"tier": "Enterprise RAG & API", "setup": "SB-G420 w/ 2 × NVIDIA L40S (96 GB VRAM)", "capacity": "70B quantized models, high concurrency", "est": "Est. $26,600 sample"},
            {"tier": "Multi-Model / Fine-Tune", "setup": "SB-G420 w/ 4 × NVIDIA L40S (192 GB VRAM)", "capacity": "Full-precision 70B+ inference & LoRA", "est": "Est. $38,500 sample"},
        ],
        "glossary_terms": ["VRAM", "NVMe", "BMC / IPMI"],
    },
    {
        "id": "storage",
        "title": "Storage & File Infrastructure",
        "eyebrow": "ZFS · TrueNAS · Ceph · Object Storage",
        "summary": "Build fast, self-healing network storage for shared engineering files, media post-production, and S3-compatible object archives without proprietary lock-in.",
        "diagram_type": "storage",
        "when_onprem": "Own your storage node when multi-terabyte datasets incur steep cloud storage and download fees, or when LAN-speed 25GbE access matters for creative and engineering teams.",
        "recommended_slugs": ["sb-s424-vault", "sb-r260-dense"],
        "tiers": [
            {"tier": "Office Shared NAS", "setup": "SB-S424 Vault (12 × 16 TB) + 128 GB RAM", "capacity": "192 TB raw · ~128 TB usable RAIDZ2", "est": "From $6,970 sample"},
            {"tier": "High-Capacity Pool", "setup": "SB-S424 Vault (24 × 16 TB) + NVMe SLOG", "capacity": "384 TB raw · ~256 TB usable w/ cache", "est": "From $12,290 sample"},
            {"tier": "Active All-Flash Pool", "setup": "SB-R260 Dense (12 × 7.68 TB NVMe)", "capacity": "92 TB raw all-flash NVMe", "est": "From $18,900 sample"},
        ],
        "glossary_terms": ["HBA", "RAID", "ECC"],
    },
    {
        "id": "backup",
        "title": "Backup & Disaster Recovery",
        "eyebrow": "3-2-1 Strategy · Immutable Repos · Off-Site DR",
        "summary": "Isolate your recovery copies from production networks using dedicated Linux Hardened Repositories, Proxmox Backup Server, or encrypted colocation replication.",
        "diagram_type": "backup",
        "when_onprem": "A separate, right-sized backup appliance prevents ransomware blast radius from reaching recovery snapshots and lets you restore terabytes over LAN in minutes instead of days.",
        "recommended_slugs": ["sb-b212-archive", "sb-s424-vault"],
        "tiers": [
            {"tier": "Local Primary Target", "setup": "SB-B212 Archive (6 × 12 TB SATA)", "capacity": "72 TB raw · ~48 TB usable RAID 6", "est": "From $3,790 sample"},
            {"tier": "Long-Retention Vault", "setup": "SB-B212 Archive (12 × 20 TB SATA)", "capacity": "240 TB raw · ~160 TB usable", "est": "From $7,030 sample"},
            {"tier": "Off-Site DR Pair", "setup": "SB-B212 + Server Box Colocation", "capacity": "Encrypted nightly replication + restore test", "est": "$3,790 + $290/mo sample"},
        ],
        "glossary_terms": ["RPO / RTO", "RAID", "BMC / IPMI"],
    },
    {
        "id": "business",
        "title": "Business Applications & ERP",
        "eyebrow": "SQL Databases · CRM / ERP · Office File Servers",
        "summary": "Dependable, low-maintenance compute for line-of-business applications—available both as whisper-quiet towers for offices without racks and 1U/2U rack nodes.",
        "diagram_type": "business",
        "when_onprem": "Ideal for clinics, accounting firms, distributors, and branch offices running licensed on-prem ERP, SQL databases, or CAD vaults requiring consistent local speed.",
        "recommended_slugs": ["sb-t100-studio", "sb-r110-edge", "sb-r240-flex"],
        "tiers": [
            {"tier": "Single Office (No Rack)", "setup": "SB-T100 Studio w/ 64 GB ECC & RAID 1", "capacity": "Quiet 28 dBA tower · 10–40 users", "est": "From $2,150 sample"},
            {"tier": "Branch Rack Node", "setup": "SB-R110 Edge w/ redundant PSUs", "capacity": "Short-depth 1U · 25–100 users", "est": "From $2,770 sample"},
            {"tier": "HQ Core ERP Host", "setup": "SB-R240 Flex w/ dual EPYC & HW RAID", "capacity": "Dual-socket redundancy · 100+ users", "est": "From $8,530 sample"},
        ],
        "glossary_terms": ["1U / 2U / 4U", "ECC", "NBD"],
    },
]

CUSTOMER_PROOF = [
    {
        "company": "Northbridge Logistics",
        "industry": "Regional Freight · Sample Case",
        "quote": "We consolidated eleven aging towers into three SB-R240 Flex hosts in two weeks. The labeled drive maps and pre-checked IPMI configs cut rack turn-up from days to an afternoon.",
        "author": "David Chen",
        "role": "IT Infrastructure Manager",
        "outcome": "11 → 3 hosts consolidated",
        "model": "SB-R240 Flex",
    },
    {
        "company": "Cinder Medical Imaging",
        "industry": "Healthcare Diagnostics · Sample Case",
        "quote": "Keeping imaging inference on our own SB-G420 in colocation gave us fixed hardware budgeting and cleared our internal compliance review faster than a public cloud waiver.",
        "author": "Priya Nair",
        "role": "Director of Systems Engineering",
        "outcome": "Fixed cost · private VRAM",
        "model": "SB-G420 Inference",
    },
    {
        "company": "Harborline Architects",
        "industry": "Design & BIM Studio · Sample Case",
        "quote": "Our old file server sounded like a turbine. The SB-T100 Studio sits under a corner desk running ECC memory and nightly backups to a colocated SB-B212 without bothering the team.",
        "author": "Hannah Lindqvist",
        "role": "Operations Lead",
        "outcome": "28 dBA office operation",
        "model": "SB-T100 Studio",
    },
]

WARRANTY_TIERS = [
    {
        "name": "Standard 3-Year",
        "code": "STD-3YR",
        "price_note": "Included with every server",
        "response": "Next business day ticket triage",
        "replacement": "Return-to-depot repair (3–5 business day turnaround)",
        "onsite": "Not included (depot shipping)",
        "support_hours": "Mon–Fri, 8 AM – 6 PM local hub time",
        "best_for": "Lab environments, spares, and clustered nodes with N+1 failover",
    },
    {
        "name": "Pro 3-Year NBD",
        "code": "PRO-3YR-NBD",
        "price_note": "+$390 sample add-on",
        "response": "2-hour critical ticket response",
        "replacement": "Advance replacement parts shipped Next Business Day",
        "onsite": "Phone / KVM guided swap included",
        "support_hours": "24/7 phone & portal for hardware-down events",
        "best_for": "Production office servers, NAS vaults, and single-site virtualization",
    },
    {
        "name": "Mission Critical 5-Year",
        "code": "MC-5YR-4HR",
        "price_note": "+$1,290 sample add-on",
        "response": "30-minute critical response + TAM",
        "replacement": "4-hour courier / onsite technician target (metro zones)",
        "onsite": "Dispatched field engineer where eligible",
        "support_hours": "24/7 direct engineer line",
        "best_for": "Core ERP, healthcare systems, GPU clusters, and colocated hosts",
    },
]

DOCS_LIBRARY = [
    {
        "slug": "first-boot-rackmount",
        "category": "Setup & Hardware",
        "title": "First Boot & Rackmounting Checklist",
        "summary": "Rail depth verification, airflow orientation, A/B power feeds, and verifying shipment against your QA burn-in sheet.",
        "read_time": "5 min read",
        "updated": "Sample v2.4",
        "body": [
            "Verify rack post spacing matches your model rail kit before unboxing (e.g., 18\"–28\" for SB-R110 Edge, 26\"–36\" for SB-R240 Flex).",
            "Mount rails from the bottom up to keep rack center of gravity low. Heavy 4U storage servers (SB-S424 Vault) require two installers or a server lift.",
            "Connect PSU 1 to your A-Feed PDU and PSU 2 to your B-Feed PDU when using redundant power supplies. Confirm green steady AC status LEDs on both modules before pressing power.",
            "Connect the dedicated IPMI management port to an isolated VLAN (never expose raw IPMI directly to the public internet). Locate the unique printed default credentials on the chassis pull-tab.",
        ],
    },
    {
        "slug": "ipmi-bmc-remote",
        "category": "Remote Management",
        "title": "Configuring BMC / IPMI & HTML5 KVM",
        "summary": "Change default credentials, assign static management IPs, configure email alerts, and mount remote ISO installers.",
        "read_time": "6 min read",
        "updated": "Sample v1.9",
        "body": [
            "During initial boot, press Delete or F2 when prompted to open BIOS setup, navigate to IPMI > BMC Network Configuration, and set a static IPv4 address on your management subnet.",
            "Immediately rotate the default administrator password using at least 16 random characters. Disable unused services (Telnet, SNMPv1/v2, IPMI-over-LAN cipher 0).",
            "To install an operating system remotely, open the HTML5 KVM console in a modern browser, select Virtual Media > ISO Image, attach your Ubuntu/Proxmox/Windows ISO, and trigger a reboot to the virtual CD device.",
            "Enable Redfish or SNMPv3 read-only telemetry to alert on fan RPM drops, PSU loss, or inlet temperatures above 32°C.",
        ],
    },
    {
        "slug": "hot-swap-drive-replacement",
        "category": "Storage & RAID",
        "title": "Safe Hot-Swap Drive Replacement Guide",
        "summary": "Identifying a faulted caddy using the chassis serial map, rebuilding RAID/ZFS pools, and verifying healthy SMART status.",
        "read_time": "4 min read",
        "updated": "Sample v2.1",
        "body": [
            "Always confirm the drive serial number in software (`lsblk -o NAME,SIZE,SERIAL`, `zpool status`, or hardware RAID CLI) before pulling a bay.",
            "Cross-check that serial against the printed Bay Placement Map attached to the top cover of every Server Box chassis, and trigger the bay locate LED (`ledctl locate=/dev/sdX`).",
            "Wait 10 seconds after unlatching the tray so spinning platters spin down cleanly. Swap the drive into the carrier using the 4 side screws without bending the backplane pin header.",
            "After inserting the replacement, monitor `zpool status` or the RAID controller UI until resilvering/rebuilding reaches 100%, then clear any transient alert LEDs.",
        ],
    },
    {
        "slug": "firmware-bios-updates",
        "category": "Maintenance",
        "title": "BIOS, BMC & HBA Firmware Lifecycle",
        "summary": "How Server Box versions tested firmware bundles, rollback precautions, and quarterly maintenance windows.",
        "read_time": "5 min read",
        "updated": "Sample v1.5",
        "body": [
            "Every server ships with a matched BIOS, BMC, and storage HBA firmware bundle recorded in its QA report. Do not update firmware during active RAID rebuilds or ZFS resilvers.",
            "Schedule updates inside a maintenance window with an active console connection. Update BMC firmware first, allow 3–5 minutes for reboot, then apply BIOS updates.",
            "For clusters, update one node at a time after migrating VMs off the host (`drain` or `live migrate`) and verify stable networking for 15 minutes before advancing to the next node.",
        ],
    },
    {
        "slug": "networking-vlans-sfp",
        "category": "Networking",
        "title": "10GbE / 25GbE Transceivers & VLAN Planning",
        "summary": "Separating management, VM traffic, and storage replication VLANs; compatible optics and DAC cable lengths.",
        "read_time": "7 min read",
        "updated": "Sample v2.0",
        "body": [
            "Separate traffic across at least three networks: Management/IPMI (1GbE isolated), Client/Production (10/25GbE bonded), and Storage/Replication (dedicated VLAN or jumbo-frame MTU 9000 link).",
            "For top-of-rack connections under 3 meters, passive SFP28 Direct Attach Copper (DAC) cables run cooler, cost less, and draw minimal power compared to optical transceivers.",
            "When running LACP (802.3ad) bonding across two switch ports, confirm both switch ports match MTU, native VLAN, and tagged trunk lists identically.",
        ],
    },
    {
        "slug": "os-deployment-notes",
        "category": "Operating Systems",
        "title": "Proxmox VE, Linux & Windows Server Tuning",
        "summary": "Recommended BIOS profiles, power governors, and ZFS/NVMe notes after installing your operating system.",
        "read_time": "6 min read",
        "updated": "Sample v1.8",
        "body": [
            "Set BIOS Power Profile to 'Balanced Performance' for virtualization hosts, or 'Maximum Performance' for latency-sensitive databases and GPU inference.",
            "For Proxmox VE / TrueNAS SCALE on ZFS, always use IT-mode HBA pass-through (never put ZFS on top of a hardware RAID-0 virtual disk). Keep 20% free pool space for best write performance.",
            "On SB-G420 Inference servers, enable 'Above 4G Decoding' and 'Resizable BAR' (pre-enabled at our factory QA bench) so Linux enumerates multi-GPU VRAM regions cleanly.",
        ],
    },
]

FAQS = [
    {
        "group": "Ordering & Pricing",
        "q": "Are the prices on this website final quotes?",
        "a": "All figures shown on this site are clearly labeled sample catalog estimates so you can compare configurations quickly. Before you pay or issue a PO, our sales team confirms live component availability, exact freight cost, and any volume discount in a formal written quote valid for 14 days.",
    },
    {
        "group": "Ordering & Pricing",
        "q": "Do you accept Purchase Orders (POs) and Net-30 terms?",
        "a": "Yes. Verified businesses, schools, healthcare providers, and government agencies can request Net-30 invoicing via Purchase Order. Credit card, ACH, and wire transfer are also supported on instant-quote orders.",
    },
    {
        "group": "Ordering & Pricing",
        "q": "What is included in the configurator base price?",
        "a": "Every base price includes the chassis, processor(s), ECC memory, listed drives, rack rail kit (for rackmount units), matched power cords, hardware burn-in testing, and the Standard 3-Year Return-to-Base warranty.",
    },
    {
        "group": "Shipping & Lead Times",
        "q": "How quickly do servers ship, and how are they packed?",
        "a": "In-stock models typically ship within 2–6 business days after our 24–48 hour burn-in check. Build-to-order and 4U GPU configurations ship in 7–15 business days. Rack servers ship in shock-isolated double-wall cartons; heavy 4U storage and GPU nodes ship strapped on freight pallets with tip/tilt indicators.",
    },
    {
        "group": "Hardware & Compatibility",
        "q": "Can I add my own drives, RAM, or GPUs later without voiding warranty?",
        "a": "Yes. Upgrading storage, memory, or PCIe cards does not void your chassis warranty. We simply ask that you keep track of original Server Box serial-tagged parts, since third-party components are covered by their own manufacturers.",
    },
    {
        "group": "Hardware & Compatibility",
        "q": "Will these rack servers run on standard 120V office wall power?",
        "a": "The SB-T100 Studio tower, SB-R110 Edge, SB-R140 Core, and SB-B212 Archive all run comfortably on standard 100–240V circuits. High-wattage builds (SB-R260 Dense and SB-G420 Inference) require 208–240V AC rack PDUs for full PSU redundancy.",
    },
    {
        "group": "Colocation & Hosting",
        "q": "Can I buy a server and have Server Box host it immediately?",
        "a": "Yes. Select the Colocation or Managed Bare-Metal Hosting option inside any product configurator. We rack, wire dual power feeds, label the asset, verify remote IPMI VPN access, and email you handoff credentials without shipping hardware to your office first.",
    },
    {
        "group": "Warranty & RMA",
        "q": "How does an Advance Replacement (NBD) warranty claim work?",
        "a": "Open a ticket or call support with the server serial number and diagnostic log (IPMI screenshot or SMART output). Once a hardware fault is verified before 3 PM local hub time, a replacement component ships via next-business-day express with a prepaid return label for the failed part.",
    },
]

COMPANY_PROCESS = [
    {
        "step": "01",
        "title": "Component Sourcing",
        "detail": "Enterprise-grade CPUs, ECC memory, drives, and chassis sourced exclusively through authorized channel distributors with full serial traceability.",
    },
    {
        "step": "02",
        "title": "Precision Assembly",
        "detail": "Built on ESD-controlled benches by systems technicians. Drive bays are serialized, labeled, and documented on a printed chassis lid map.",
    },
    {
        "step": "03",
        "title": "24–72h Burn-in QA",
        "detail": "Every unit passes MemTest86, sustained thermal load, fan-curve verification, dual-PSU failover tests, and SMART drive baseline checks before boxing.",
    },
    {
        "step": "04",
        "title": "Firmware & Pre-Config",
        "detail": "Matched BIOS, BMC, and HBA firmware bundles applied. Optional OS pre-installation, static IPMI IP, or VLAN labeling completed per your quote.",
    },
    {
        "step": "05",
        "title": "Crated Delivery or Rack-Up",
        "detail": "Ships in shock-mounted freight cartons or moves directly into our colocation cage with remote IPMI VPN credentials handed off on turn-up day.",
    },
]

INFRA_HUBS = [
    {
        "city": "Austin, TX (HQ & Build Lab)",
        "type": "Assembly · Burn-in QA · RMA Depot",
        "details": "Primary integration floor, spares inventory, and US-Central colocation cage (sample hub).",
        "transit": "Tier III-aligned · A+B N+1 power · 100G multi-carrier",
    },
    {
        "city": "Ashburn, VA (US-East)",
        "type": "Colocation & 4-Hr Spares Hub",
        "details": "Low-latency east coast colocation racks and advance replacement parts staging (sample hub).",
        "transit": "Dual fiber paths · direct cloud on-ramps",
    },
    {
        "city": "Frankfurt, DE (EU-Central)",
        "type": "EU Colocation & Depot",
        "details": "GDPR-aligned colocation facility and European warranty repair staging (sample hub).",
        "transit": "100% renewable power contract · DE-CIX proximity",
    },
]

SAMPLE_RMAS = {
    "SB-R240-001": {
        "serial": "SB-R240-001",
        "model": "SB-R240 Flex",
        "sku": "SB-R240-E9",
        "plan": "Pro 3-Year NBD Advance Replacement",
        "status": "Active",
        "purchased": "2025-04-14",
        "expires": "2028-04-14",
        "burn_in": "Passed 48h soak (QA-88241)",
        "note": "Eligible for advance parts replacement and 24/7 hardware-down phone line.",
    },
    "SB-S424-042": {
        "serial": "SB-S424-042",
        "model": "SB-S424 Vault",
        "sku": "SB-S424-Z2",
        "plan": "Mission Critical 5-Year 4-Hour Onsite",
        "status": "Active",
        "purchased": "2025-09-02",
        "expires": "2030-09-02",
        "burn_in": "Passed 48h surface scan (QA-91008)",
        "note": "Metro 4-hour courier coverage enabled (Ashburn, VA hub).",
    },
    "SB-G420-019": {
        "serial": "SB-G420-019",
        "model": "SB-G420 Inference",
        "sku": "SB-G420-AI",
        "plan": "Pro 3-Year NBD Advance Replacement",
        "status": "Active",
        "purchased": "2026-11-18",
        "expires": "2029-11-18",
        "burn_in": "Passed 48h GPU/CUDA stress (QA-94512)",
        "note": "4 × L40S factory retention brackets installed. Contact engineering before shipping.",
    },
    "SB-T100-088": {
        "serial": "SB-T100-088",
        "model": "SB-T100 Studio",
        "sku": "SB-T100-TW",
        "plan": "Standard 3-Year Return-to-Base",
        "status": "Expired",
        "purchased": "2023-06-11",
        "expires": "2026-06-11",
        "burn_in": "Passed 24h quiet soak (QA-54109)",
        "note": "Warranty expired. Eligible for paid depot repair or 1-year hardware extension quote.",
    },
}

CONTACT_CHANNELS = [
    {
        "title": "Sales Engineering",
        "detail": "Architecture sizing, custom GPU builds, volume quotes, and Net-30 PO setup.",
        "email": "sales@serverbox.example",
        "phone": "+1 (512) 555-0140",
        "hours": "Mon–Fri · 8 AM – 7 PM CT",
        "sla": "Reply within 1 business day",
    },
    {
        "title": "Hardware Support & RMA",
        "detail": "Diagnostics, IPMI troubleshooting, drive failures, and warranty replacements.",
        "email": "support@serverbox.example",
        "phone": "+1 (512) 555-0199",
        "hours": "24/7 for Pro & Mission Critical plans",
        "sla": "Under 2 hours (critical Pro SLA)",
    },
    {
        "title": "Colocation & Remote Hands",
        "detail": "Rack turn-ups, cross-connects, visitor escorts, and managed bare-metal onboarding.",
        "email": "noc@serverbox.example",
        "phone": "+1 (512) 555-0182",
        "hours": "24/7 Network Operations Desk",
        "sla": "30-minute critical rack alert triage",
    },
]
