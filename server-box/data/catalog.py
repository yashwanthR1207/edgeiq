"""
Sample hardware catalog, configurator options, compatibility rules,
and colocation tiers for Server Box.

NOTE: All product specs, pricing, lead times, and SKUs are realistic
sample data for demonstration purposes.
"""

from copy import deepcopy

# Global technical glossary for plain-language tooltips and explanations
GLOSSARY = {
    "ECC": "Error-Correcting Code memory automatically detects and repairs single-bit memory errors to prevent silent data corruption and crashes.",
    "NVMe": "Non-Volatile Memory Express SSD storage connected over PCIe lanes for much lower latency and higher throughput than SATA drives.",
    "U.2": "A hot-swappable 2.5-inch NVMe drive bay standard used in enterprise servers so drives can be replaced without opening the chassis.",
    "RAID": "Redundant Array of Independent Disks combines multiple drives for mirroring (RAID 1/10) or parity protection (RAID 5/6) against drive failure.",
    "HBA": "Host Bus Adapter connects drives directly to the operating system without hardware RAID abstraction, preferred for ZFS and TrueNAS.",
    "BMC / IPMI": "Baseboard Management Controller provides an isolated network port to power-cycle, monitor thermals, and view console video remotely even if the OS is down.",
    "SFP+ / SFP28": "Pluggable fiber or direct-attach copper transceiver ports supporting 10GbE (SFP+) or 25GbE (SFP28) networking.",
    "Redundant PSU": "Dual independent power supplies allowing the server to stay online if one power supply or upstream power circuit fails.",
    "1U / 2U / 4U": "Standard rack unit height (1U = 1.75 inches / 44.45 mm). Taller chassis fit more drives, PCIe cards, and quieter airflow.",
    "VRAM": "Dedicated GPU video memory that determines the maximum AI model size and batch size you can load per graphics card.",
    "RPO / RTO": "Recovery Point Objective (how much recent data loss is acceptable) and Recovery Time Objective (how quickly systems must be restored).",
    "NBD": "Next Business Day hardware replacement dispatch or onsite technician arrival after a fault is confirmed.",
}

WARRANTY_OPTIONS = [
    {
        "id": "std-3yr",
        "label": "Standard 3-Year Return-to-Base",
        "delta": 0,
        "summary": "Parts & depot repair, next-business-day ticket triage",
    },
    {
        "id": "pro-3yr-nbd",
        "label": "Pro 3-Year NBD Advance Replacement",
        "delta": 390,
        "summary": "Advance replacement parts shipped next business day + 24/7 phone support",
    },
    {
        "id": "mc-5yr-4hr",
        "label": "Mission Critical 5-Year 4-Hour Onsite",
        "delta": 1290,
        "summary": "4-hour onsite technician target (metro hubs) + dedicated TAM",
    },
]

DEPLOYMENT_OPTIONS = [
    {
        "id": "ship",
        "label": "Ship Hardware to Your Facility",
        "delta": 0,
        "monthly": 0,
        "summary": "Shock-mounted freight crating, rail kit included, labeled power cords",
    },
    {
        "id": "colo-basic",
        "label": "Server Box Colocation (Rack + Power + 1 Gbps)",
        "delta": 150,
        "monthly_per_u": 145,
        "summary": "We rack, cable, and burn-in in our facility. Includes /29 IPv4 & IPMI VPN",
    },
    {
        "id": "colo-managed",
        "label": "Managed Bare-Metal Hosting (OS + Monitoring + Backups)",
        "delta": 350,
        "monthly_per_u": 265,
        "summary": "Includes patching windows, 24/7 monitoring, 10 Gbps port, and 2 TB off-site backup",
    },
]

HOSTING_TIERS = [
    {
        "id": "single-u",
        "name": "Single-Server Colocation",
        "monthly": "$145 – $580 / mo",
        "monthly_detail": "Sample estimate based on 1U–4U height",
        "summary": "Own the hardware outright and host it inside a monitored Tier III-aligned colocation cage without building a server room.",
        "includes": [
            "A+B redundant power feeds (up to 400W–1200W per U allocation)",
            "1 Gbps unmetered blend (10 Gbps upgrade available)",
            "Isolated private VLAN for IPMI / BMC console access",
            "2 hours/quarter remote hands included",
        ],
    },
    {
        "id": "private-rack",
        "name": "Half & Full Private Racks",
        "monthly": "$1,450 – $2,750 / mo",
        "monthly_detail": "Sample estimate (20U half / 42U full)",
        "summary": "Dedicated lockable cabinet space with custom cross-connects for multi-node virtualization clusters, SANs, and private clouds.",
        "includes": [
            "20A/30A 208V dual-feed metered power",
            "Dual 10GbE redundant uplink handoffs",
            "Private cage access & escorted biometric entry",
            "Direct fiber cross-connects to major cloud regions",
        ],
    },
    {
        "id": "managed-metal",
        "name": "Managed Bare-Metal Hosting",
        "monthly": "From $265 / mo add-on",
        "monthly_detail": "Added to any Server Box hardware purchase",
        "summary": "Our systems engineers handle hardware monitoring, firmware patching windows, failed-drive swaps, and off-site backup checks.",
        "includes": [
            "Proactive thermal, SMART, and PSU health telemetry",
            "Scheduled BIOS/BMC and OS security patch cycles",
            "Hardware replacement SLA handled automatically",
            "Includes 2 TB encrypted off-site backup repository",
        ],
    },
]

SERVERS = [
    {
        "id": "sb-r110-edge",
        "slug": "sb-r110-edge",
        "sku": "SB-R110-G5",
        "name": "SB-R110 Edge",
        "tagline": "Compact 1U compute node for branch offices, firewalls, and business apps.",
        "category": "Rack Server",
        "form_factor": "1U Rackmount",
        "rack_units": 1,
        "cpu_family": "AMD EPYC",
        "featured": False,
        "workloads": ["Business Applications", "Virtualization"],
        "primary_workload": "Business Applications",
        "image": "/static/images/server-1u-rack.jpg",
        "image_alt": "SB-R110 Edge 1U matte charcoal rackmount server with 4 front hot-swap drive bays",
        "pricing_mode": "instant",
        "base_price": 2490,
        "price_display": "$2,490",
        "price_note": "Starting sample price",
        "stock_status": "in_stock",
        "stock_label": "In stock · Ships in 2 business days",
        "lead_time_days": 2,
        "popularity_rank": 6,
        "short_summary": {
            "processor": "AMD EPYC 4344P (8C / 16T)",
            "memory": "32 GB – 128 GB ECC DDR5",
            "storage": "4× 2.5\" NVMe / SATA hot-swap",
            "form_factor": "1U Rackmount (19.5\" depth)",
            "workload": "Business Apps & Edge",
        },
        "metrics": {
            "base_cores": 8,
            "max_memory_gb": 128,
            "max_bays": 4,
            "base_watts": 145,
        },
        "overview": "Built for IT teams that need reliable, low-power rack compute in tight cabinets or branch closets. With short-depth 19.5-inch rails, whisper-class airflow profiles, and dedicated IPMI remote management, the SB-R110 Edge replaces aging tower hardware cleanly.",
        "best_for": [
            "Branch office Active Directory, DNS, DHCP, and lightweight virtualization",
            "High-throughput routing, reverse proxies, and Kubernetes worker nodes",
            "Small-team ERP backends, web services, and CI/CD build agents",
        ],
        "specs": {
            "Compute": [
                ("Processor", "AMD EPYC 4344P (up to 4584PX option)"),
                ("Socket Count", "1 × AM5 Enterprise"),
                ("Cores / Threads", "8 Cores / 16 Threads (base) · up to 16C / 32T"),
                ("Base / Boost Clock", "3.8 GHz Base / 5.3 GHz Boost"),
            ],
            "Memory": [
                ("Memory Type", "DDR5-4800 / 5200 ECC Unbuffered (UDIMM)"),
                ("DIMM Slots", "4 slots (2 channels)"),
                ("Installed / Max", "32 GB standard · up to 128 GB"),
            ],
            "Storage & Bays": [
                ("Front Bays", "4 × 2.5\" Hot-Swap NVMe / SATA"),
                ("Internal Boot", "2 × M.2 2280 NVMe PCIe 4.0"),
                ("Controller", "Integrated Software RAID (0/1/10) or HBA mode"),
            ],
            "Expansion & Networking": [
                ("Network Ports", "2 × 10GbE RJ45 + 1 × Dedicated 1GbE IPMI"),
                ("PCIe Expansion", "1 × PCIe 5.0 x16 Low-Profile riser"),
                ("Front I/O", "2 × USB 3.2, UID button, Power/Health LEDs"),
            ],
            "Power & Chassis": [
                ("Power Supply", "400W Platinum Single (500W Redundant optional)"),
                ("Dimensions (W × H × D)", "17.2\" × 1.7\" × 19.5\" (437 × 43 × 495 mm)"),
                ("Weight (est.)", "21 lbs / 9.5 kg configured"),
                ("Typical Acoustics", "38–46 dBA under mixed workload"),
            ],
            "Management & Security": [
                ("Remote Mgmt", "Dedicated BMC / IPMI 2.0 with HTML5 KVM"),
                ("Hardware Security", "TPM 2.0 module, lockable bezel optional"),
                ("Burn-in QA", "24-hour thermal & MemTest86 verification"),
            ],
        },
        "compatibility": {
            "os_list": ["Proxmox VE 8.x", "Ubuntu Server 22.04 / 24.04 LTS", "Red Hat Enterprise Linux 9", "Windows Server 2022 / 2025", "VMware ESXi 8.0", "pfSense / OPNsense"],
            "rail_kit": "Included tool-less short-depth 2-post/4-post adjustable rail kit (18\"–28\" depth)",
            "power_req": "100–240V AC standard NEMA 5-15P or C13/C14 PDU cord",
            "transceivers": "Supports Cat6A 10GBASE-T; optional SFP+ card uses Intel/Finisar 10G optics",
            "ambient": "10°C – 35°C (50°F – 95°F) operating, up to 80% non-condensing humidity",
        },
        "in_the_box": [
            "Configured SB-R110 Edge chassis with QA burn-in report",
            "Adjustable rack rail kit & cage nut pack",
            "Power cord(s) matched to PSU choice (C13/C14 or NEMA 5-15P)",
            "Quick-start rack guide with printed IPMI default credentials sticker",
        ],
        "diagram": {
            "front_bays": 4,
            "front_layout": "1u-4bay",
            "front_callouts": [
                {"id": "f1", "label": "Power & UID Controls", "detail": "Front power switch, unit locator LED, and drive/fault indicator bank."},
                {"id": "f2", "label": "Hot-Swap Bays 0–3", "detail": "Four 2.5\" SATA or U.2 NVMe sleds with tool-less release latches."},
                {"id": "f3", "label": "Front USB Service Ports", "detail": "Two USB 3.2 Gen 1 ports for local OS media or keyboard crash-cart."},
            ],
            "rear_callouts": [
                {"id": "r1", "label": "PSU Bay (Single / Redundant)", "detail": "400W Platinum fixed or optional dual 500W hot-swap redundant modules."},
                {"id": "r2", "label": "Dedicated IPMI Port", "detail": "Isolated 1GbE RJ45 management interface for out-of-band BMC & KVM."},
                {"id": "r3", "label": "Dual 10GbE LAN", "detail": "2 × 10GBASE-T RJ45 ports compatible with existing Cat6A switching."},
                {"id": "r4", "label": "PCIe 5.0 x16 Low-Profile", "detail": "Expansion slot for dual SFP+ / SFP28 NIC or external HBA."},
            ],
        },
        "config": {
            "cpu": [
                {"id": "epyc-4344p", "label": "AMD EPYC 4344P (8C / 16T, 3.8 GHz)", "delta": 0, "watts": 0, "cores": 8},
                {"id": "epyc-4464p", "label": "AMD EPYC 4464P (12C / 24T, 3.7 GHz)", "delta": 290, "watts": 25, "cores": 12},
                {"id": "epyc-4584px", "label": "AMD EPYC 4584PX (16C / 32T, 4.2 GHz)", "delta": 640, "watts": 45, "cores": 16},
            ],
            "ram": [
                {"id": "32gb", "label": "32 GB (2 × 16 GB) DDR5-4800 ECC", "delta": 0, "watts": 10},
                {"id": "64gb", "label": "64 GB (2 × 32 GB) DDR5-4800 ECC", "delta": 260, "watts": 16},
                {"id": "128gb", "label": "128 GB (4 × 32 GB) DDR5-4800 ECC", "delta": 620, "watts": 28},
            ],
            "boot": [
                {"id": "boot-480", "label": "2 × 480 GB Enterprise M.2 NVMe (RAID 1 OS Mirror)", "delta": 0, "watts": 8},
                {"id": "boot-960", "label": "2 × 960 GB Enterprise M.2 NVMe (RAID 1 OS Mirror)", "delta": 210, "watts": 10},
            ],
            "storage": [
                {"id": "st-none", "label": "0 Data Drives (Bring Your Own Caddies Included)", "delta": 0, "watts": 0, "bays": 0},
                {"id": "st-2x192", "label": "2 × 1.92 TB U.2 Enterprise NVMe SSD", "delta": 760, "watts": 22, "bays": 2},
                {"id": "st-4x192", "label": "4 × 1.92 TB U.2 Enterprise NVMe SSD", "delta": 1480, "watts": 44, "bays": 4},
                {"id": "st-4x384", "label": "4 × 3.84 TB U.2 Enterprise NVMe SSD", "delta": 2590, "watts": 48, "bays": 4},
            ],
            "network": [
                {"id": "nic-onboard", "label": "Onboard 2 × 10GbE RJ45 + 1GbE IPMI", "delta": 0, "watts": 0},
                {"id": "nic-25g", "label": "Add Dual-Port 25GbE SFP28 PCIe NIC", "delta": 310, "watts": 15},
            ],
            "psu": [
                {"id": "psu-single", "label": "Single 400W Platinum PSU", "delta": 0, "watts": 0},
                {"id": "psu-red", "label": "Redundant Dual 500W Platinum PSUs (Hot-Swap)", "delta": 280, "watts": 12},
            ],
        },
        "compatibility_rules": [
            {
                "id": "r110-4nvme-psu",
                "when": {"storage": ["st-4x384"], "psu": ["psu-single"]},
                "severity": "warning",
                "message": "Four high-capacity enterprise NVMe drives are recommended with Redundant Dual 500W PSUs for continuous production workloads.",
                "fix_field": "psu",
                "fix_value": "psu-red",
                "fix_label": "Switch to Redundant Dual 500W",
            }
        ],
    },
    {
        "id": "sb-r140-core",
        "slug": "sb-r140-core",
        "sku": "SB-R140-X5",
        "name": "SB-R140 Core",
        "tagline": "Balanced 1U Xeon virtualization host with 8 hot-swap bays and DDR5 RDIMM.",
        "category": "Rack Server",
        "form_factor": "1U Rackmount",
        "rack_units": 1,
        "cpu_family": "Intel Xeon",
        "featured": False,
        "workloads": ["Virtualization", "Business Applications"],
        "primary_workload": "Virtualization",
        "image": "/static/images/server-1u-rack.jpg",
        "image_alt": "SB-R140 Core 1U enterprise rackmount server chassis on cool gray backdrop",
        "pricing_mode": "instant",
        "base_price": 4250,
        "price_display": "$4,250",
        "price_note": "Starting sample price",
        "stock_status": "in_stock",
        "stock_label": "In stock · Ships in 3 business days",
        "lead_time_days": 3,
        "popularity_rank": 4,
        "short_summary": {
            "processor": "Intel Xeon Silver 4514Y (16C / 32T)",
            "memory": "64 GB – 512 GB ECC DDR5",
            "storage": "8× 2.5\" NVMe / SAS hot-swap",
            "form_factor": "1U Rackmount (26\" depth)",
            "workload": "Virtualization & Web",
        },
        "metrics": {
            "base_cores": 16,
            "max_memory_gb": 512,
            "max_bays": 8,
            "base_watts": 225,
        },
        "overview": "A workhorse 1U node engineered for dense virtual machine clusters, container hosts, and SaaS application tiers. Eight front-accessible 2.5\" bays and registered ECC DDR5 memory deliver predictable uptime with minimal rack footprint.",
        "best_for": [
            "3-node Proxmox VE or VMware vSphere virtualization clusters",
            "Production PostgreSQL / MySQL web databases",
            "Low-latency microservice and Kubernetes control/worker fleets",
        ],
        "specs": {
            "Compute": [
                ("Processor", "Intel Xeon Silver 4514Y (Gold 6526Y option)"),
                ("Socket Count", "1 × LGA4677 (5th Gen Xeon Scalable)"),
                ("Cores / Threads", "16 Cores / 32 Threads (base)"),
                ("Base / Boost Clock", "2.0 GHz Base / 3.4 GHz Turbo"),
            ],
            "Memory": [
                ("Memory Type", "DDR5-4800 / 5200 ECC Registered (RDIMM)"),
                ("DIMM Slots", "8 slots (8 memory channels)"),
                ("Installed / Max", "64 GB standard · up to 512 GB"),
            ],
            "Storage & Bays": [
                ("Front Bays", "8 × 2.5\" Hot-Swap NVMe / SAS / SATA"),
                ("Internal Boot", "2 × M.2 2280 NVMe (HW RAID 1 optional)"),
                ("Controller", "Broadcom HBA 9500-8i or RAID 9560-8i optional"),
            ],
            "Expansion & Networking": [
                ("Network Ports", "2 × 10GbE SFP+ + 2 × 1GbE + 1 × Dedicated IPMI"),
                ("PCIe Expansion", "2 × PCIe 5.0 x16 Low-Profile slots"),
                ("Front I/O", "2 × USB 3.2, VGA/Diagnostic port, Status LEDs"),
            ],
            "Power & Chassis": [
                ("Power Supply", "Dual 800W Titanium Redundant (Hot-Swap)"),
                ("Dimensions (W × H × D)", "17.2\" × 1.7\" × 26.0\" (437 × 43 × 660 mm)"),
                ("Weight (est.)", "31 lbs / 14.1 kg configured"),
                ("Typical Acoustics", "48–56 dBA (standard data center cabinet)"),
            ],
            "Management & Security": [
                ("Remote Mgmt", "Redfish-compatible BMC / IPMI 2.0, HTML5 iKVM"),
                ("Hardware Security", "TPM 2.0, Silicon Root of Trust, Bezel lock"),
                ("Burn-in QA", "48-hour CPU, RAM & NVMe endurance soak"),
            ],
        },
        "compatibility": {
            "os_list": ["VMware ESXi 8.0 U2+", "Proxmox VE 8.x", "Red Hat Enterprise Linux 9", "Ubuntu Server 24.04 LTS", "Windows Server 2022 / 2025", "Rocky Linux 9"],
            "rail_kit": "Included sliding tool-less 4-post rail kit (25\"–34\" rack post depth)",
            "power_req": "Dual 100–240V AC (C13/C14 PDU cords included)",
            "transceivers": "Validated with Intel, FS, and Mellanox 10GBASE-SR/LR SFP+ and DAC cables",
            "ambient": "10°C – 35°C (50°F – 95°F) operating in front-to-back airflow racks",
        },
        "in_the_box": [
            "Configured SB-R140 Core server + 48-hour QA burn-in certificate",
            "Sliding tool-less rack rails + cable management arm",
            "2 × C13/C14 1.8m PDU cords (labeled A-Feed / B-Feed)",
            "Snap-on lockable honeycomb security bezel",
        ],
        "diagram": {
            "front_bays": 8,
            "front_layout": "1u-8bay",
            "front_callouts": [
                {"id": "f1", "label": "Left Ear Controls", "detail": "Power, reset, UID toggle, and health warning LEDs."},
                {"id": "f2", "label": "Hot-Swap Bays 0–7", "detail": "Eight 2.5\" SAS/SATA/NVMe bays on tri-mode backplane."},
                {"id": "f3", "label": "Service Pull-Tab", "detail": "Slide-out asset tag with serial number, MAC addresses, and QR docs link."},
            ],
            "rear_callouts": [
                {"id": "r1", "label": "Dual 800W Titanium PSUs", "detail": "1+1 hot-swap redundant power modules for A/B rack feeds."},
                {"id": "r2", "label": "Dedicated IPMI & Dual 1GbE", "detail": "Separate BMC console port plus twin management Ethernet ports."},
                {"id": "r3", "label": "Dual 10GbE SFP+", "detail": "Fiber/DAC uplinks ready for VLAN trunking and cluster replication."},
                {"id": "r4", "label": "2 × PCIe 5.0 x16 Slots", "detail": "Expand with 25GbE/100GbE NICs, Fibre Channel, or external HBA."},
            ],
        },
        "config": {
            "cpu": [
                {"id": "xeon-4514y", "label": "Intel Xeon Silver 4514Y (16C / 32T, 2.0 GHz)", "delta": 0, "watts": 0, "cores": 16},
                {"id": "xeon-5515p", "label": "Intel Xeon Gold 5515+ (8C / 16T, 3.2 GHz high clock)", "delta": 420, "watts": 15, "cores": 8},
                {"id": "xeon-6526y", "label": "Intel Xeon Gold 6526Y (16C / 32T, 2.8 GHz)", "delta": 980, "watts": 45, "cores": 16},
            ],
            "ram": [
                {"id": "64gb", "label": "64 GB (4 × 16 GB) DDR5-4800 ECC RDIMM", "delta": 0, "watts": 18},
                {"id": "128gb", "label": "128 GB (8 × 16 GB) DDR5-4800 ECC RDIMM", "delta": 490, "watts": 36},
                {"id": "256gb", "label": "256 GB (8 × 32 GB) DDR5-4800 ECC RDIMM", "delta": 1240, "watts": 48},
                {"id": "512gb", "label": "512 GB (8 × 64 GB) DDR5-4800 ECC RDIMM", "delta": 2890, "watts": 64},
            ],
            "boot": [
                {"id": "boot-480", "label": "2 × 480 GB Enterprise M.2 NVMe (RAID 1)", "delta": 0, "watts": 8},
                {"id": "boot-960", "label": "2 × 960 GB Enterprise M.2 NVMe (RAID 1)", "delta": 210, "watts": 10},
            ],
            "storage": [
                {"id": "st-2x192", "label": "2 × 1.92 TB U.2 Enterprise NVMe SSD", "delta": 0, "watts": 22, "bays": 2},
                {"id": "st-4x192", "label": "4 × 1.92 TB U.2 Enterprise NVMe SSD", "delta": 740, "watts": 44, "bays": 4},
                {"id": "st-8x384", "label": "8 × 3.84 TB U.2 Enterprise NVMe SSD", "delta": 4120, "watts": 88, "bays": 8},
                {"id": "st-4x240-sas", "label": "4 × 2.4 TB 10K Enterprise SAS HDD", "delta": 380, "watts": 32, "bays": 4},
            ],
            "controller": [
                {"id": "ctrl-hba", "label": "Tri-Mode HBA (IT Mode for ZFS / vSAN / Ceph)", "delta": 0, "watts": 12},
                {"id": "ctrl-raid", "label": "Hardware RAID 9560-8i (4 GB Cache + SuperCap)", "delta": 480, "watts": 18},
            ],
            "network": [
                {"id": "nic-onboard", "label": "Onboard 2 × 10GbE SFP+ (no optics)", "delta": 0, "watts": 0},
                {"id": "nic-25g", "label": "Add Dual-Port 25GbE SFP28 Mellanox ConnectX-6", "delta": 540, "watts": 18},
            ],
            "psu": [
                {"id": "psu-800r", "label": "Dual 800W Titanium Redundant PSUs (Included)", "delta": 0, "watts": 0},
            ],
        },
        "compatibility_rules": [
            {
                "id": "r140-sas-nvme-note",
                "when": {"storage": ["st-8x384"], "controller": ["ctrl-raid"]},
                "severity": "info",
                "message": "For 8 × NVMe SSD arrays, HBA/direct-PCIe pass-through avoids cache bottlenecks in Proxmox ZFS, Ceph, and vSAN.",
                "fix_field": "controller",
                "fix_value": "ctrl-hba",
                "fix_label": "Switch to HBA (IT Mode)",
            }
        ],
    },
    {
        "id": "sb-r240-flex",
        "slug": "sb-r240-flex",
        "sku": "SB-R240-E9",
        "name": "SB-R240 Flex",
        "tagline": "Dual-socket 2U flagship built for virtualization clusters, ERP, and hybrid storage.",
        "category": "Rack Server",
        "form_factor": "2U Rackmount",
        "rack_units": 2,
        "cpu_family": "AMD EPYC",
        "featured": True,
        "workloads": ["Virtualization", "Business Applications", "Storage"],
        "primary_workload": "Virtualization",
        "image": "/static/images/server-2u-rack.jpg",
        "image_alt": "SB-R240 Flex 2U dual-socket enterprise server chassis with 12 front drive bays",
        "pricing_mode": "instant",
        "base_price": 7890,
        "price_display": "$7,890",
        "price_note": "Starting sample price",
        "stock_status": "in_stock",
        "stock_label": "In stock · Ships in 3–5 business days",
        "lead_time_days": 4,
        "popularity_rank": 1,
        "short_summary": {
            "processor": "Dual AMD EPYC 9354 (64C / 128T total)",
            "memory": "128 GB – 1.5 TB ECC DDR5",
            "storage": "12× 3.5\"/2.5\" Hybrid + 2× Rear NVMe",
            "form_factor": "2U Rackmount (29\" depth)",
            "workload": "Virtualization & ERP",
        },
        "metrics": {
            "base_cores": 64,
            "max_memory_gb": 1536,
            "max_bays": 14,
            "base_watts": 410,
        },
        "overview": "Our most ordered production server for mid-size and growing enterprises. Dual 4th Gen AMD EPYC processors, 24 DDR5 memory channels, and 12 flexible front bays consolidate legacy multi-rack stacks into quiet, serviceable 2U nodes.",
        "best_for": [
            "Consolidating 20–60 production virtual machines per host",
            "Enterprise SQL, SAP/ERP, and multi-tenant SaaS workloads",
            "Hybrid NVMe + HDD software-defined storage nodes (Ceph / ZFS)",
        ],
        "specs": {
            "Compute": [
                ("Processor", "2 × AMD EPYC 9354 (32C each · 64C / 128T total)"),
                ("Socket Count", "2 × SP5 (LGA6096)"),
                ("Upgradable To", "2 × AMD EPYC 9554 (128C / 256T total)"),
                ("Base / Boost Clock", "3.25 GHz Base / 3.80 GHz Boost"),
            ],
            "Memory": [
                ("Memory Type", "DDR5-4800 ECC Registered (RDIMM)"),
                ("DIMM Slots", "24 slots (12 channels per socket)"),
                ("Installed / Max", "128 GB standard · up to 1.5 TB"),
            ],
            "Storage & Bays": [
                ("Front Bays", "12 × 3.5\" / 2.5\" Hot-Swap (4 × Tri-Mode NVMe capable)"),
                ("Rear Bays", "2 × 2.5\" Hot-Swap NVMe OS Mirror bays"),
                ("Controller", "Tri-Mode HBA standard · HW RAID 16i optional"),
            ],
            "Expansion & Networking": [
                ("Network Ports", "2 × 25GbE SFP28 OCP 3.0 + 1 × Dedicated IPMI"),
                ("PCIe Expansion", "4 × PCIe 5.0 x16 Full-Height / Half-Length + 2 × Low-Profile"),
                ("GPU Support", "Up to 2 × single-slot or dual-slot L4/L40S class (w/ 1600W PSU)"),
            ],
            "Power & Chassis": [
                ("Power Supply", "Dual 1200W Titanium Redundant (1600W option)"),
                ("Dimensions (W × H × D)", "17.2\" × 3.5\" × 29.0\" (437 × 89 × 737 mm)"),
                ("Weight (est.)", "52 lbs / 23.6 kg configured"),
                ("Typical Acoustics", "44–54 dBA adaptive fan curve"),
            ],
            "Management & Security": [
                ("Remote Mgmt", "OpenBMC / Redfish + IPMI 2.0 HTML5 KVM"),
                ("Hardware Security", "AMD Infinity Guard, TPM 2.0, Chassis intrusion switch"),
                ("Burn-in QA", "48-hour full-load thermal, memory & storage soak"),
            ],
        },
        "compatibility": {
            "os_list": ["Proxmox VE 8.x", "VMware ESXi 8.0", "Ubuntu Server 22.04 / 24.04 LTS", "Red Hat Enterprise Linux 9", "Windows Server 2022 / 2025", "TrueNAS SCALE"],
            "rail_kit": "Included tool-less sliding 4-post rail kit (26\"–36\" post depth) + cable arm",
            "power_req": "Dual 200–240V AC recommended for 1600W PSUs; 100–240V on 1200W",
            "transceivers": "OCP 3.0 25GbE SFP28 accepts 10G/25G optics and passive DAC (≤3m)",
            "ambient": "10°C – 35°C (50°F – 95°F) operating, front-to-back airflow",
        },
        "in_the_box": [
            "Configured SB-R240 Flex 2U chassis + signed QA test log",
            "Tool-less sliding rail kit & hinged cable management arm",
            "2 × C13/C14 heavy-duty power cords (C19/C20 if 1600W selected)",
            "Lockable aluminum front bezel with 2 keys",
        ],
        "diagram": {
            "front_bays": 12,
            "front_layout": "2u-12bay",
            "front_callouts": [
                {"id": "f1", "label": "Left Control Ear", "detail": "Power button, reset pinhole, UID locator, fault LED, and dual USB 3.2."},
                {"id": "f2", "label": "Drive Bays 0–7 (SAS/SATA)", "detail": "Eight hot-swap 3.5\"/2.5\" bays for bulk VM storage or archive arrays."},
                {"id": "f3", "label": "Drive Bays 8–11 (Tri-Mode NVMe)", "detail": "Four U.2/U.3 NVMe-wired bays for low-latency databases or ZFS cache."},
            ],
            "rear_callouts": [
                {"id": "r1", "label": "Dual Redundant PSUs", "detail": "Hot-swap 1200W or 1600W Titanium modules supporting A/B power feeds."},
                {"id": "r2", "label": "2 × Rear 2.5\" NVMe OS Mirror", "detail": "Dedicated boot drives isolated from front data bays for clean OS recovery."},
                {"id": "r3", "label": "OCP 3.0 25GbE SFP28", "detail": "Field-replaceable network card for 25GbE or optional 100GbE uplinks."},
                {"id": "r4", "label": "Dedicated IPMI & Serial", "detail": "Out-of-band BMC port with Redfish API and remote virtual media."},
                {"id": "r5", "label": "PCIe 5.0 Expansion Risers", "detail": "Four full-height x16 slots for HBAs, NICs, or accelerator cards."},
            ],
        },
        "config": {
            "cpu": [
                {"id": "2x-9354", "label": "Dual AMD EPYC 9354 (64C / 128T total)", "delta": 0, "watts": 0, "cores": 64},
                {"id": "2x-9454", "label": "Dual AMD EPYC 9454 (96C / 192T total)", "delta": 2650, "watts": 60, "cores": 96},
                {"id": "2x-9554", "label": "Dual AMD EPYC 9554 (128C / 256T total)", "delta": 5490, "watts": 140, "cores": 128},
            ],
            "ram": [
                {"id": "128gb", "label": "128 GB (8 × 16 GB) DDR5-4800 ECC RDIMM", "delta": 0, "watts": 36},
                {"id": "256gb", "label": "256 GB (8 × 32 GB) DDR5-4800 ECC RDIMM", "delta": 980, "watts": 48},
                {"id": "512gb", "label": "512 GB (16 × 32 GB) DDR5-4800 ECC RDIMM", "delta": 2490, "watts": 84},
                {"id": "1024gb", "label": "1 TB (16 × 64 GB) DDR5-4800 ECC RDIMM", "delta": 5990, "watts": 112},
            ],
            "boot": [
                {"id": "boot-960", "label": "2 × 960 GB Rear Hot-Swap NVMe (RAID 1)", "delta": 0, "watts": 14},
                {"id": "boot-192", "label": "2 × 1.92 TB Rear Hot-Swap NVMe (RAID 1)", "delta": 380, "watts": 16},
            ],
            "storage": [
                {"id": "st-4x384", "label": "4 × 3.84 TB Enterprise NVMe U.2", "delta": 0, "watts": 44, "bays": 4},
                {"id": "st-4x384-6x12", "label": "4 × 3.84 TB NVMe + 6 × 12 TB Enterprise SAS", "delta": 1950, "watts": 98, "bays": 10},
                {"id": "st-12x20", "label": "12 × 20 TB Enterprise SATA/SAS HDD (240 TB raw)", "delta": 4680, "watts": 118, "bays": 12},
            ],
            "controller": [
                {"id": "ctrl-hba", "label": "Tri-Mode 16-Port HBA (IT Mode)", "delta": 0, "watts": 14},
                {"id": "ctrl-raid", "label": "Hardware RAID 16i (8 GB Cache + SuperCap)", "delta": 640, "watts": 22},
            ],
            "network": [
                {"id": "nic-25g", "label": "OCP 3.0 Dual 25GbE SFP28 (Included)", "delta": 0, "watts": 0},
                {"id": "nic-100g", "label": "Upgrade to Dual 100GbE QSFP28 OCP 3.0", "delta": 820, "watts": 24},
            ],
            "psu": [
                {"id": "psu-1200", "label": "Dual 1200W Titanium Redundant PSUs", "delta": 0, "watts": 0},
                {"id": "psu-1600", "label": "Dual 1600W Titanium Redundant PSUs", "delta": 340, "watts": 10},
            ],
        },
        "compatibility_rules": [
            {
                "id": "r240-9554-psu",
                "when": {"cpu": ["2x-9554"], "psu": ["psu-1200"]},
                "severity": "warning",
                "message": "Dual 128-core EPYC 9554 processors combined with 10+ drives benefit from 1600W Titanium PSUs to preserve N+1 redundancy headroom.",
                "fix_field": "psu",
                "fix_value": "psu-1600",
                "fix_label": "Upgrade to Dual 1600W PSUs",
            },
            {
                "id": "r240-12hdd-nvme",
                "when": {"storage": ["st-12x20"], "controller": ["ctrl-hba"]},
                "severity": "info",
                "message": "All 12 front bays populated. OS remains isolated on the 2 rear hot-swap NVMe bays so full ZFS or RAID 6 capacity stays available.",
                "fix_field": None,
                "fix_value": None,
                "fix_label": None,
            },
        ],
    },
    {
        "id": "sb-r260-dense",
        "slug": "sb-r260-dense",
        "sku": "SB-R260-NV",
        "name": "SB-R260 Dense",
        "tagline": "All-flash 24-bay 2U NVMe platform for high-throughput databases and private clouds.",
        "category": "Rack Server",
        "form_factor": "2U Rackmount",
        "rack_units": 2,
        "cpu_family": "Intel Xeon",
        "featured": False,
        "workloads": ["Virtualization", "Storage", "Business Applications"],
        "primary_workload": "Virtualization",
        "image": "/static/images/server-2u-rack.jpg",
        "image_alt": "SB-R260 Dense 2U all-flash NVMe enterprise server chassis",
        "pricing_mode": "instant",
        "base_price": 11450,
        "price_display": "$11,450",
        "price_note": "Starting sample price",
        "stock_status": "build_to_order",
        "stock_label": "Build to order · 7–10 business days",
        "lead_time_days": 9,
        "popularity_rank": 5,
        "short_summary": {
            "processor": "Dual Intel Xeon Gold 6530 (64C total)",
            "memory": "256 GB – 2 TB ECC DDR5",
            "storage": "24× 2.5\" NVMe U.2 all-flash",
            "form_factor": "2U Rackmount (30\" depth)",
            "workload": "Databases & Private Cloud",
        },
        "metrics": {
            "base_cores": 64,
            "max_memory_gb": 2048,
            "max_bays": 24,
            "base_watts": 495,
        },
        "overview": "Engineered for IOPS-sensitive platforms where spinning disks or SATA SSDs cannot keep up. Direct-attached PCIe 4.0/5.0 lanes across 24 front NVMe bays keep latency predictable for large transactional databases and hyperconverged VM storage.",
        "best_for": [
            "Large OLTP databases (Oracle, SQL Server, PostgreSQL)",
            "VMware vSAN Express Storage Architecture or Ceph all-flash pools",
            "High-concurrency VDI and analytics staging environments",
        ],
        "specs": {
            "Compute": [
                ("Processor", "2 × Intel Xeon Gold 6530 (32C each · 64C / 128T)"),
                ("Socket Count", "2 × LGA4677 (5th Gen Xeon Scalable)"),
                ("Base / Boost Clock", "2.1 GHz Base / 4.0 GHz Turbo"),
                ("Built-in Accelerators", "Intel QAT, DLB, DSA for compression & encryption"),
            ],
            "Memory": [
                ("Memory Type", "DDR5-4800 / 5600 ECC Registered (RDIMM)"),
                ("DIMM Slots", "32 slots (16 per socket)"),
                ("Installed / Max", "256 GB standard · up to 2 TB"),
            ],
            "Storage & Bays": [
                ("Front Bays", "24 × 2.5\" Hot-Swap NVMe U.2/U.3 (Direct PCIe)"),
                ("Internal Boot", "2 × M.2 2280 NVMe BOSS-style RAID 1 card"),
                ("Max Raw Flash", "Up to 184 TB using 7.68 TB drives (368 TB quote)"),
            ],
            "Expansion & Networking": [
                ("Network Ports", "2 × 25GbE SFP28 OCP 3.0 + 1 × Dedicated IPMI"),
                ("PCIe Expansion", "4 × PCIe 5.0 x16 slots (dual 100GbE / 200GbE ready)"),
            ],
            "Power & Chassis": [
                ("Power Supply", "Dual 2000W Titanium Redundant (200–240V AC)"),
                ("Dimensions (W × H × D)", "17.2\" × 3.5\" × 30.2\" (437 × 89 × 767 mm)"),
                ("Weight (est.)", "58 lbs / 26.3 kg configured"),
                ("Typical Acoustics", "52–62 dBA (data center racks)"),
            ],
            "Management & Security": [
                ("Remote Mgmt", "Redfish / IPMI 2.0 HTML5 KVM + Telemetry"),
                ("Hardware Security", "TPM 2.0, Signed Firmware, Secure Boot"),
                ("Burn-in QA", "72-hour all-bay NVMe thermal & I/O validation"),
            ],
        },
        "compatibility": {
            "os_list": ["VMware ESXi 8.0", "Proxmox VE 8.x", "Red Hat Enterprise Linux 9", "Ubuntu Server 24.04 LTS", "Windows Server 2025", "SUSE Linux Enterprise 15"],
            "rail_kit": "Included heavy-duty sliding rails (27\"–37\" rack depth)",
            "power_req": "Requires 200–240V AC circuit for full 2000W PSU output (C19/C20 cords included)",
            "transceivers": "Supports 25GbE SFP28 and optional 100GbE QSFP28 optics/DAC",
            "ambient": "10°C – 32°C (50°F – 90°F) recommended for 24-bay all-flash loads",
        },
        "in_the_box": [
            "Configured SB-R260 Dense 2U server + 72-hour soak report",
            "Heavy-duty sliding rail kit + cable management arm",
            "2 × C19/C20 2.0m high-amp PDU cords",
            "Lockable security front bezel",
        ],
        "diagram": {
            "front_bays": 24,
            "front_layout": "2u-24bay",
            "front_callouts": [
                {"id": "f1", "label": "Status & Thermal Bar", "detail": "Front ambient intake sensor, UID LED, and power controls."},
                {"id": "f2", "label": "24 × U.2 NVMe Bays", "detail": "All-flash vertical hot-swap bays with direct PCIe routing to both CPUs."},
            ],
            "rear_callouts": [
                {"id": "r1", "label": "Dual 2000W Titanium PSUs", "detail": "High-efficiency 208–240V redundant modules with C20 inlets."},
                {"id": "r2", "label": "Dual 25GbE / 100GbE OCP 3.0", "detail": "Primary cluster fabric interface with hardware RDMA support."},
                {"id": "r3", "label": "Dedicated IPMI Port", "detail": "Isolated 1GbE out-of-band console with Redfish REST telemetry."},
                {"id": "r4", "label": "4 × PCIe 5.0 x16 Slots", "detail": "Room for redundant 100GbE fabric NICs or external backup FC HBAs."},
            ],
        },
        "config": {
            "cpu": [
                {"id": "2x-6530", "label": "Dual Intel Xeon Gold 6530 (64C / 128T)", "delta": 0, "watts": 0, "cores": 64},
                {"id": "2x-6548y", "label": "Dual Intel Xeon Gold 6548Y+ (64C, 2.5 GHz base)", "delta": 1850, "watts": 40, "cores": 64},
                {"id": "2x-8562y", "label": "Dual Intel Xeon Platinum 8562Y+ (64C, 2.8 GHz)", "delta": 4100, "watts": 80, "cores": 64},
            ],
            "ram": [
                {"id": "256gb", "label": "256 GB (16 × 16 GB) DDR5-4800 ECC", "delta": 0, "watts": 60},
                {"id": "512gb", "label": "512 GB (16 × 32 GB) DDR5-4800 ECC", "delta": 1890, "watts": 84},
                {"id": "1024gb", "label": "1 TB (32 × 32 GB) DDR5-4800 ECC", "delta": 4950, "watts": 140},
                {"id": "2048gb", "label": "2 TB (32 × 64 GB) DDR5-4800 ECC", "delta": 11400, "watts": 195},
            ],
            "boot": [
                {"id": "boot-960", "label": "2 × 960 GB Internal M.2 NVMe (RAID 1)", "delta": 0, "watts": 10},
            ],
            "storage": [
                {"id": "st-8x384", "label": "8 × 3.84 TB U.2 Enterprise NVMe (30.7 TB raw)", "delta": 0, "watts": 88, "bays": 8},
                {"id": "st-16x384", "label": "16 × 3.84 TB U.2 Enterprise NVMe (61.4 TB raw)", "delta": 5120, "watts": 176, "bays": 16},
                {"id": "st-12x768", "label": "12 × 7.68 TB U.2 Enterprise NVMe (92.2 TB raw)", "delta": 7450, "watts": 140, "bays": 12},
            ],
            "network": [
                {"id": "nic-25g", "label": "Dual 25GbE SFP28 OCP 3.0", "delta": 0, "watts": 0},
                {"id": "nic-100g", "label": "Dual 100GbE QSFP28 OCP 3.0 + RDMA", "delta": 940, "watts": 28},
            ],
            "psu": [
                {"id": "psu-2000", "label": "Dual 2000W Titanium Redundant (200–240V)", "delta": 0, "watts": 0},
            ],
        },
        "compatibility_rules": [
            {
                "id": "r260-voltage",
                "when": {"storage": ["st-16x384"]},
                "severity": "info",
                "message": "Requires 200–240V AC rack PDU feeds (C20 plugs) to deliver full 2000W redundant output under peak NVMe write loads.",
                "fix_field": None,
                "fix_value": None,
                "fix_label": None,
            }
        ],
    },
    {
        "id": "sb-g420-inference",
        "slug": "sb-g420-inference",
        "sku": "SB-G420-AI",
        "name": "SB-G420 Inference",
        "tagline": "4U thermal-engineered GPU server for private LLM inference, RAG, and vision AI.",
        "category": "GPU / AI Server",
        "form_factor": "4U Rackmount",
        "rack_units": 4,
        "cpu_family": "AMD EPYC",
        "featured": True,
        "workloads": ["AI Workloads", "Virtualization"],
        "primary_workload": "AI Workloads",
        "image": "/static/images/server-4u-gpu.jpg",
        "image_alt": "SB-G420 Inference 4U matte charcoal GPU compute server chassis",
        "pricing_mode": "quote",
        "base_price": 16800,
        "price_display": "Quote required",
        "price_note": "Est. $16,800 – $38,500 sample",
        "stock_status": "build_to_order",
        "stock_label": "Build to order · 10–15 business days",
        "lead_time_days": 12,
        "popularity_rank": 2,
        "short_summary": {
            "processor": "Dual AMD EPYC 9254 + up to 4× GPUs",
            "memory": "256 GB – 1.5 TB ECC DDR5",
            "storage": "8× 2.5\" NVMe U.2 hot-swap",
            "form_factor": "4U Rackmount (31\" depth)",
            "workload": "AI & LLM Inference",
        },
        "metrics": {
            "base_cores": 48,
            "max_memory_gb": 1536,
            "max_bays": 8,
            "base_watts": 920,
        },
        "overview": "Purpose-built for teams moving AI inference, fine-tuning, and computer vision onto private, predictable infrastructure. Four full-height PCIe 5.0 dual-slot GPU bays with isolated cooling tunnels prevent thermal throttling without requiring liquid cooling.",
        "best_for": [
            "Private on-prem LLM inference & RAG document pipelines (up to 192 GB VRAM)",
            "Computer vision, defect inspection, and real-time video analytics",
            "Scientific simulation, rendering, and small-batch model fine-tuning",
        ],
        "specs": {
            "Compute": [
                ("CPU", "2 × AMD EPYC 9254 (24C each · 48C / 96T total)"),
                ("GPU Bays", "4 × Dual-Slot Full-Length PCIe 5.0 x16 (up to 350W/card)"),
                ("Validated GPUs", "NVIDIA L4, L40S 48 GB, RTX 6000 Ada 48 GB"),
                ("Total Max VRAM", "Up to 192 GB ECC VRAM across 4 cards"),
            ],
            "Memory": [
                ("Memory Type", "DDR5-4800 ECC Registered (RDIMM)"),
                ("DIMM Slots", "24 slots (12 channels per socket)"),
                ("Installed / Max", "256 GB standard · up to 1.5 TB"),
            ],
            "Storage & Bays": [
                ("Front Bays", "8 × 2.5\" Hot-Swap NVMe U.2 for fast dataset loading"),
                ("Internal Boot", "2 × M.2 2280 NVMe (RAID 1 OS mirror)"),
            ],
            "Expansion & Networking": [
                ("Network Ports", "2 × 25GbE SFP28 + 1 × Dedicated IPMI"),
                ("Additional PCIe", "2 × PCIe 5.0 x16 (for 100GbE / NVMe-oF fabric)"),
            ],
            "Power & Chassis": [
                ("Power Supply", "Dual 2400W Titanium Redundant (208–240V) · 3200W option"),
                ("Dimensions (W × H × D)", "17.2\" × 7.0\" × 31.0\" (437 × 178 × 787 mm)"),
                ("Weight (est.)", "78 lbs / 35.4 kg with 4 × GPUs installed"),
                ("Cooling", "6 × Counter-rotating hot-swap PWM airflow fans"),
            ],
            "Management & Security": [
                ("Remote Mgmt", "OpenBMC / IPMI 2.0 + GPU thermal/ECC telemetry"),
                ("Burn-in QA", "48-hour CUDA/vLLM thermal stress & PCIe link check"),
                ("Pre-load Option", "Ubuntu 24.04 + NVIDIA driver + Docker / CUDA kit"),
            ],
        },
        "compatibility": {
            "os_list": ["Ubuntu Server 22.04 / 24.04 LTS (Recommended)", "Red Hat Enterprise Linux 9", "Rocky Linux 9", "Proxmox VE 8.x (PCIe GPU passthrough)", "Windows Server 2022"],
            "rail_kit": "Included heavy-duty 4U load-rated sliding rails (28\"–38\" depth)",
            "power_req": "Requires dedicated 208–240V 20A/30A circuits (C19/C20 cords); not standard 110V wall outlet",
            "transceivers": "25GbE SFP28 included; 100GbE QSFP28 optional for multi-node training",
            "ambient": "10°C – 30°C (50°F – 86°F) recommended under sustained 4-GPU load",
        },
        "in_the_box": [
            "Configured SB-G420 Inference 4U chassis + GPU seating brackets",
            "48-hour thermal & VRAM test report",
            "Load-rated 4U sliding rail kit + C19/C20 PDU cords",
            "Optional pre-installed CUDA / Docker Compose starter image",
        ],
        "diagram": {
            "front_bays": 8,
            "front_layout": "4u-gpu",
            "front_callouts": [
                {"id": "f1", "label": "High-Airflow GPU Intake", "detail": "Unobstructed perforated mesh feeding cool air straight through four GPU tunnels."},
                {"id": "f2", "label": "8 × Lower U.2 NVMe Bays", "detail": "Dedicated fast dataset and model checkpoint bays below the intake chamber."},
                {"id": "f3", "label": "Status & Thermal Bar", "detail": "Dual power/health indicators, fan fault alert, and USB service port."},
            ],
            "rear_callouts": [
                {"id": "r1", "label": "4 × Dual-Slot GPU Exhaust Bays", "detail": "PCIe 5.0 x16 slots with rear GPU retention brackets for freight safety."},
                {"id": "r2", "label": "Dual 2400W / 3200W PSUs", "detail": "208–240V Titanium redundant modules sized for peak GPU transients."},
                {"id": "r3", "label": "Dual 25GbE + IPMI", "detail": "Dedicated BMC console plus twin 25GbE uplinks for fast weight sync."},
                {"id": "r4", "label": "Auxiliary PCIe 5.0 Slots", "detail": "Optional 100GbE InfiniBand / RoCE fabric card for multi-node clusters."},
            ],
        },
        "config": {
            "gpu": [
                {"id": "gpu-2xl4", "label": "2 × NVIDIA L4 (48 GB total VRAM, 72W each)", "delta": 0, "watts": 144},
                {"id": "gpu-2xl40s", "label": "2 × NVIDIA L40S (96 GB total VRAM, 350W each)", "delta": 9800, "watts": 700},
                {"id": "gpu-4xl40s", "label": "4 × NVIDIA L40S (192 GB total VRAM, 350W each)", "delta": 21200, "watts": 1400},
                {"id": "gpu-none", "label": "GPU-Ready Barebones (0 GPUs, bring your own)", "delta": -4200, "watts": 0},
            ],
            "cpu": [
                {"id": "2x-9254", "label": "Dual AMD EPYC 9254 (48C / 96T)", "delta": 0, "watts": 0, "cores": 48},
                {"id": "2x-9354", "label": "Dual AMD EPYC 9354 (64C / 128T)", "delta": 1450, "watts": 40, "cores": 64},
            ],
            "ram": [
                {"id": "256gb", "label": "256 GB DDR5-4800 ECC RDIMM", "delta": 0, "watts": 48},
                {"id": "512gb", "label": "512 GB DDR5-4800 ECC RDIMM", "delta": 1490, "watts": 72},
                {"id": "1024gb", "label": "1 TB DDR5-4800 ECC RDIMM", "delta": 4300, "watts": 110},
            ],
            "storage": [
                {"id": "st-4x384", "label": "4 × 3.84 TB NVMe U.2 (15.3 TB raw)", "delta": 0, "watts": 44, "bays": 4},
                {"id": "st-8x384", "label": "8 × 3.84 TB NVMe U.2 (30.7 TB raw)", "delta": 2480, "watts": 88, "bays": 8},
            ],
            "network": [
                {"id": "nic-25g", "label": "Dual 25GbE SFP28 (Included)", "delta": 0, "watts": 0},
                {"id": "nic-100g", "label": "Add Dual 100GbE QSFP28 RoCE NIC", "delta": 960, "watts": 30},
            ],
            "psu": [
                {"id": "psu-2400", "label": "Dual 2400W Titanium Redundant (208–240V)", "delta": 0, "watts": 0},
                {"id": "psu-3200", "label": "Dual 3200W Titanium Redundant (208–240V)", "delta": 620, "watts": 15},
            ],
        },
        "compatibility_rules": [
            {
                "id": "g420-4gpu-psu",
                "when": {"gpu": ["gpu-4xl40s"], "psu": ["psu-2400"]},
                "severity": "error",
                "message": "Four L40S GPUs (1,400W GPU load alone) require Dual 3200W Titanium PSUs to maintain safe thermal headroom and N+1 redundancy.",
                "fix_field": "psu",
                "fix_value": "psu-3200",
                "fix_label": "Switch to Dual 3200W PSUs",
            },
            {
                "id": "g420-gpu-ram",
                "when": {"gpu": ["gpu-4xl40s"], "ram": ["256gb"]},
                "severity": "info",
                "message": "With 192 GB VRAM installed, consider 512 GB system RAM to avoid CPU bottlenecking during dataset preprocessing and multi-model loading.",
                "fix_field": "ram",
                "fix_value": "512gb",
                "fix_label": "Upgrade to 512 GB RAM",
            },
        ],
    },
    {
        "id": "sb-s424-vault",
        "slug": "sb-s424-vault",
        "sku": "SB-S424-Z2",
        "name": "SB-S424 Vault",
        "tagline": "4U 24-bay enterprise storage server tuned for TrueNAS, ZFS, and Ceph.",
        "category": "Storage Server",
        "form_factor": "4U Rackmount",
        "rack_units": 4,
        "cpu_family": "AMD EPYC",
        "featured": True,
        "workloads": ["Storage", "Backup"],
        "primary_workload": "Storage",
        "image": "/static/images/server-storage-4u.jpg",
        "image_alt": "SB-S424 Vault 4U 24-bay enterprise storage server chassis",
        "pricing_mode": "instant",
        "base_price": 6490,
        "price_display": "$6,490",
        "price_note": "Starting sample price (incl. 12× 16 TB)",
        "stock_status": "in_stock",
        "stock_label": "In stock · Ships in 4–6 business days",
        "lead_time_days": 5,
        "popularity_rank": 3,
        "short_summary": {
            "processor": "AMD EPYC 8224P (24C / 48T)",
            "memory": "64 GB – 512 GB ECC DDR5",
            "storage": "24× 3.5\" SAS/SATA + 2× NVMe cache",
            "form_factor": "4U Rackmount (27\" depth)",
            "workload": "Storage & File Infra",
        },
        "metrics": {
            "base_cores": 24,
            "max_memory_gb": 512,
            "max_bays": 26,
            "base_watts": 360,
        },
        "overview": "Designed with ZFS and software-defined storage engineers in mind. The SB-S424 Vault pairs an efficient 24-core EPYC 8004 processor with a SAS3 expander backplane, rear mirrored OS drives, and optional NVMe SLOG/L2ARC cache for steady multi-user throughput.",
        "best_for": [
            "Primary company NAS, SMB/NFS shares, and media editing storage",
            "S3-compatible object storage (MinIO / Ceph) pools",
            "Scalable repositories up to 528 TB raw in a single 4U enclosure",
        ],
        "specs": {
            "Compute": [
                ("Processor", "AMD EPYC 8224P (24C / 48T, Siena low-power)"),
                ("Socket Count", "1 × SP6 (LGA4844)"),
                ("Base / Boost Clock", "2.55 GHz Base / 3.0 GHz Boost"),
            ],
            "Memory": [
                ("Memory Type", "DDR5-4800 ECC Registered (RDIMM)"),
                ("DIMM Slots", "6 slots (6 memory channels)"),
                ("Installed / Max", "64 GB standard · up to 512 GB"),
            ],
            "Storage & Bays": [
                ("Front Bays", "24 × 3.5\" Hot-Swap SAS3/SATA3 (up to 22 TB/bay)"),
                ("Rear OS / Cache", "2 × 2.5\" Hot-Swap NVMe + 2 × Internal M.2"),
                ("Controller", "Broadcom SAS 9500-16i HBA (IT Mode for ZFS)"),
            ],
            "Expansion & Networking": [
                ("Network Ports", "2 × 25GbE SFP28 OCP 3.0 + 1 × Dedicated IPMI"),
                ("PCIe Expansion", "4 × PCIe 5.0 x16 slots (external JBOD expansion ready)"),
            ],
            "Power & Chassis": [
                ("Power Supply", "Dual 1200W Platinum Redundant (Hot-Swap)"),
                ("Dimensions (W × H × D)", "17.2\" × 7.0\" × 27.0\" (437 × 178 × 686 mm)"),
                ("Weight (est.)", "84 lbs / 38.1 kg (12 drives) · 102 lbs (24 drives)"),
                ("Cooling", "3 × Mid-wall 120mm low-RPM hot-swap fans (quiet airflow)"),
            ],
            "Management & Security": [
                ("Remote Mgmt", "BMC / IPMI 2.0 HTML5 KVM + Drive LED locate"),
                ("Hardware Security", "TPM 2.0, Key-locked drive bezel optional"),
                ("Burn-in QA", "Full surface scan + SMART baseline saved per drive serial"),
            ],
        },
        "compatibility": {
            "os_list": ["TrueNAS SCALE / CORE (Recommended)", "Ubuntu Server 24.04 + OpenZFS", "Proxmox Backup Server", "Red Hat Enterprise Linux 9", "Windows Server 2022 / 2025", "MinIO Enterprise"],
            "rail_kit": "Included heavy-duty 4U sliding rails (25\"–35\" post depth)",
            "power_req": "Dual 100–240V AC (C13/C14 cords included; 200–240V optimal at 24 drives)",
            "transceivers": "Supports 10G/25G SFP28 fiber & DAC; optional 100G QSFP28 card",
            "ambient": "10°C – 35°C (50°F – 95°F) operating",
        },
        "in_the_box": [
            "Configured SB-S424 Vault 4U chassis (drives packed in foam-isolated freight crate)",
            "Drive serial-to-bay placement map printed & attached to top lid",
            "Heavy-duty 4U sliding rails & 2 × C13/C14 PDU cords",
            "Pre-flashed IT-mode HBA firmware verified",
        ],
        "diagram": {
            "front_bays": 24,
            "front_layout": "4u-24bay",
            "front_callouts": [
                {"id": "f1", "label": "Left Control Strip", "detail": "Power, reset, alarm mute, overheat LED, and twin USB ports."},
                {"id": "f2", "label": "24 × 3.5\" Hot-Swap Bays", "detail": "Six columns of four SAS3/SATA3 bays with individual activity/fault LEDs."},
            ],
            "rear_callouts": [
                {"id": "r1", "label": "Dual 1200W Platinum PSUs", "detail": "Hot-swap 1+1 redundant power modules protecting continuous rebuilds."},
                {"id": "r2", "label": "2 × Rear 2.5\" NVMe Bays", "detail": "Dedicated mirrored OS boot or ZFS SLOG write-intent log cache."},
                {"id": "r3", "label": "Dual 25GbE SFP28 OCP 3.0", "detail": "Line-rate NFS/SMB/iSCSI throughput for multi-user teams."},
                {"id": "r4", "label": "Dedicated IPMI & JBOD Slots", "detail": "Add SAS expansion cards to daisy-chain extra 24-bay disk shelves."},
            ],
        },
        "config": {
            "cpu": [
                {"id": "epyc-8224p", "label": "AMD EPYC 8224P (24C / 48T, 200W TDP)", "delta": 0, "watts": 0, "cores": 24},
                {"id": "epyc-8324p", "label": "AMD EPYC 8324P (32C / 64T, 180W TDP)", "delta": 640, "watts": 0, "cores": 32},
            ],
            "ram": [
                {"id": "64gb", "label": "64 GB DDR5-4800 ECC RDIMM", "delta": 0, "watts": 18},
                {"id": "128gb", "label": "128 GB DDR5-4800 ECC RDIMM (recommended for ZFS)", "delta": 480, "watts": 32},
                {"id": "256gb", "label": "256 GB DDR5-4800 ECC RDIMM", "delta": 1220, "watts": 54},
            ],
            "storage": [
                {"id": "st-12x16", "label": "12 × 16 TB Enterprise SATA HDD (192 TB raw)", "delta": 0, "watts": 96, "bays": 12},
                {"id": "st-16x16", "label": "16 × 16 TB Enterprise SATA HDD (256 TB raw)", "delta": 1480, "watts": 128, "bays": 16},
                {"id": "st-24x16", "label": "24 × 16 TB Enterprise SATA HDD (384 TB raw)", "delta": 4380, "watts": 192, "bays": 24},
                {"id": "st-24x22", "label": "24 × 22 TB Enterprise SAS HDD (528 TB raw)", "delta": 7850, "watts": 216, "bays": 24},
            ],
            "boot": [
                {"id": "boot-480", "label": "2 × 480 GB M.2 OS Mirror (No Cache SSDs)", "delta": 0, "watts": 8},
                {"id": "boot-slog", "label": "2 × 480 GB OS Mirror + 2 × 1.6 TB NVMe SLOG/Cache", "delta": 940, "watts": 28},
            ],
            "network": [
                {"id": "nic-25g", "label": "Dual 25GbE SFP28 OCP 3.0 (Included)", "delta": 0, "watts": 0},
                {"id": "nic-100g", "label": "Dual 100GbE QSFP28 OCP 3.0", "delta": 820, "watts": 24},
            ],
            "psu": [
                {"id": "psu-1200", "label": "Dual 1200W Platinum Redundant PSUs", "delta": 0, "watts": 0},
            ],
        },
        "compatibility_rules": [
            {
                "id": "s424-zfs-ram",
                "when": {"storage": ["st-24x16", "st-24x22"], "ram": ["64gb"]},
                "severity": "warning",
                "message": "For ZFS pools above 300 TB raw, 128 GB+ ECC RAM is recommended to keep metadata caching responsive during scrubs and snapshots.",
                "fix_field": "ram",
                "fix_value": "128gb",
                "fix_label": "Upgrade to 128 GB ECC RAM",
            }
        ],
    },
    {
        "id": "sb-b212-archive",
        "slug": "sb-b212-archive",
        "sku": "SB-B212-BK",
        "name": "SB-B212 Archive",
        "tagline": "Cost-efficient 2U 12-bay immutable backup and off-site replication appliance.",
        "category": "Backup Appliance",
        "form_factor": "2U Rackmount",
        "rack_units": 2,
        "cpu_family": "Intel Xeon",
        "featured": False,
        "workloads": ["Backup", "Storage"],
        "primary_workload": "Backup",
        "image": "/static/images/server-2u-rack.jpg",
        "image_alt": "SB-B212 Archive 2U 12-bay enterprise backup server",
        "pricing_mode": "instant",
        "base_price": 3790,
        "price_display": "$3,790",
        "price_note": "Starting sample price (incl. 6× 12 TB)",
        "stock_status": "in_stock",
        "stock_label": "In stock · Ships in 2–4 business days",
        "lead_time_days": 3,
        "popularity_rank": 7,
        "short_summary": {
            "processor": "Intel Xeon E-2468 (8C / 16T)",
            "memory": "32 GB – 128 GB ECC DDR5",
            "storage": "12× 3.5\" SATA HDD + 2× M.2 OS",
            "form_factor": "2U Rackmount (25\" depth)",
            "workload": "Backup & DR",
        },
        "metrics": {
            "base_cores": 8,
            "max_memory_gb": 128,
            "max_bays": 12,
            "base_watts": 215,
        },
        "overview": "A dedicated, hardened backup target designed to sit separately from your production virtualization cluster. Ideal for Veeam Linux Hardened Repositories, Proxmox Backup Server, or encrypted off-site replication inside a colocation cage.",
        "best_for": [
            "Immutable Veeam / Proxmox Backup Server repositories",
            "Off-site 3-2-1 backup replication target (colocation ready)",
            "Compliance retention archives with low idle wattage",
        ],
        "specs": {
            "Compute": [
                ("Processor", "Intel Xeon E-2468 (8C / 16T, 2.6 GHz base)"),
                ("Socket Count", "1 × LGA1700 Enterprise"),
                ("Hardware Security", "TPM 2.0 + isolated management VLAN port"),
            ],
            "Memory": [
                ("Memory Type", "DDR5-4800 ECC Unbuffered (UDIMM)"),
                ("DIMM Slots", "4 slots"),
                ("Installed / Max", "32 GB standard · up to 128 GB"),
            ],
            "Storage & Bays": [
                ("Front Bays", "12 × 3.5\" Hot-Swap Enterprise SATA HDD"),
                ("Internal Boot", "2 × M.2 2280 NVMe (RAID 1 OS mirror)"),
                ("Max Raw Capacity", "Up to 240 TB using 20 TB drives"),
            ],
            "Expansion & Networking": [
                ("Network Ports", "2 × 10GbE RJ45 + 1 × Dedicated 1GbE IPMI"),
                ("PCIe Expansion", "2 × PCIe 4.0 x8 slots"),
            ],
            "Power & Chassis": [
                ("Power Supply", "Dual 700W Platinum Redundant (Hot-Swap)"),
                ("Dimensions (W × H × D)", "17.2\" × 3.5\" × 25.0\" (437 × 89 × 635 mm)"),
                ("Weight (est.)", "46 lbs / 20.9 kg configured"),
                ("Typical Acoustics", "42–50 dBA"),
            ],
            "Management & Security": [
                ("Remote Mgmt", "BMC / IPMI 2.0 (air-gap friendly, disable when idle)"),
                ("Burn-in QA", "24-hour HDD surface & RAID consistency check"),
            ],
        },
        "compatibility": {
            "os_list": ["Proxmox Backup Server 3.x", "Ubuntu 24.04 LTS (Veeam Hardened Repo)", "TrueNAS SCALE", "Debian 12", "Windows Server 2022"],
            "rail_kit": "Included tool-less 4-post rail kit (24\"–34\" rack depth)",
            "power_req": "Dual 100–240V AC (C13/C14 cords included)",
            "transceivers": "10GBASE-T RJ45 onboard; optional 10GbE/25GbE SFP card",
            "ambient": "10°C – 35°C (50°F – 95°F)",
        },
        "in_the_box": [
            "Configured SB-B212 Archive 2U server",
            "Drive bay serial sticker sheet + burn-in log",
            "Sliding rack rail kit + 2 × C13/C14 PDU cords",
        ],
        "diagram": {
            "front_bays": 12,
            "front_layout": "2u-12bay",
            "front_callouts": [
                {"id": "f1", "label": "Left Status Ear", "detail": "Power, reset, fault indicator, and front USB maintenance port."},
                {"id": "f2", "label": "12 × 3.5\" Backup Bays", "detail": "Enterprise CMR SATA bays pre-labeled for fast drive swaps."},
            ],
            "rear_callouts": [
                {"id": "r1", "label": "Dual 700W Platinum PSUs", "detail": "Redundant power protects multi-hour backup verification jobs."},
                {"id": "r2", "label": "Dedicated IPMI Port", "detail": "Connect to a separate out-of-band switch away from production traffic."},
                {"id": "r3", "label": "Dual 10GbE RJ45", "detail": "Fast nightly backup ingest over standard Cat6A cabling."},
            ],
        },
        "config": {
            "cpu": [
                {"id": "e-2468", "label": "Intel Xeon E-2468 (8C / 16T)", "delta": 0, "watts": 0, "cores": 8},
                {"id": "e-2488", "label": "Intel Xeon E-2488 (8C / 16T, 3.2 GHz)", "delta": 260, "watts": 15, "cores": 8},
            ],
            "ram": [
                {"id": "32gb", "label": "32 GB DDR5-4800 ECC", "delta": 0, "watts": 10},
                {"id": "64gb", "label": "64 GB DDR5-4800 ECC", "delta": 260, "watts": 16},
                {"id": "128gb", "label": "128 GB DDR5-4800 ECC", "delta": 620, "watts": 28},
            ],
            "storage": [
                {"id": "st-6x12", "label": "6 × 12 TB Enterprise SATA HDD (72 TB raw)", "delta": 0, "watts": 48, "bays": 6},
                {"id": "st-12x12", "label": "12 × 12 TB Enterprise SATA HDD (144 TB raw)", "delta": 1490, "watts": 96, "bays": 12},
                {"id": "st-12x20", "label": "12 × 20 TB Enterprise SATA HDD (240 TB raw)", "delta": 3240, "watts": 116, "bays": 12},
            ],
            "boot": [
                {"id": "boot-480", "label": "2 × 480 GB M.2 NVMe (RAID 1 OS Mirror)", "delta": 0, "watts": 8},
            ],
            "network": [
                {"id": "nic-10g", "label": "Onboard Dual 10GbE RJ45", "delta": 0, "watts": 0},
                {"id": "nic-25g", "label": "Add Dual 25GbE SFP28 NIC", "delta": 310, "watts": 15},
            ],
            "psu": [
                {"id": "psu-700r", "label": "Dual 700W Platinum Redundant PSUs", "delta": 0, "watts": 0},
            ],
        },
        "compatibility_rules": [],
    },
    {
        "id": "sb-t100-studio",
        "slug": "sb-t100-studio",
        "sku": "SB-T100-TW",
        "name": "SB-T100 Studio",
        "tagline": "Quiet office-ready ECC tower server for small teams without a server rack.",
        "category": "Tower Server",
        "form_factor": "Mid-Tower",
        "rack_units": 0,
        "cpu_family": "Intel Xeon",
        "featured": False,
        "workloads": ["Business Applications", "Backup"],
        "primary_workload": "Business Applications",
        "image": "/static/images/server-tower.jpg",
        "image_alt": "SB-T100 Studio quiet matte charcoal mid-tower enterprise server",
        "pricing_mode": "instant",
        "base_price": 1890,
        "price_display": "$1,890",
        "price_note": "Starting sample price",
        "stock_status": "in_stock",
        "stock_label": "In stock · Ships in 2 business days",
        "lead_time_days": 2,
        "popularity_rank": 8,
        "short_summary": {
            "processor": "Intel Xeon E-2436 (6C / 12T)",
            "memory": "32 GB – 128 GB ECC DDR5",
            "storage": "4× 3.5\"/2.5\" + 2× M.2 NVMe",
            "form_factor": "Mid-Tower (28 dBA quiet)",
            "workload": "Small Office & Apps",
        },
        "metrics": {
            "base_cores": 6,
            "max_memory_gb": 128,
            "max_bays": 6,
            "base_watts": 95,
        },
        "overview": "No rack, no noise, no consumer desktop compromises. The SB-T100 Studio brings server-grade ECC DDR5 memory, remote BMC/IPMI management, and four tool-less drive bays into a discreet charcoal chassis engineered for open studios, clinics, and accounting firms.",
        "best_for": [
            "Offices running local accounting, CAD vault, or ERP databases",
            "Medical, legal, and design studios needing quiet on-site file servers",
            "Retail back-office servers and on-site backup staging",
        ],
        "specs": {
            "Compute": [
                ("Processor", "Intel Xeon E-2436 (6C / 12T, 2.9 GHz base)"),
                ("Socket Count", "1 × LGA1700 Enterprise"),
                ("Base / Boost Clock", "2.9 GHz Base / 5.0 GHz Turbo"),
            ],
            "Memory": [
                ("Memory Type", "DDR5-4800 ECC Unbuffered (UDIMM)"),
                ("DIMM Slots", "4 slots"),
                ("Installed / Max", "32 GB standard · up to 128 GB"),
            ],
            "Storage & Bays": [
                ("Internal Bays", "4 × 3.5\" / 2.5\" Easy-Access Vibration-Damped Bays"),
                ("M.2 Slots", "2 × M.2 2280 NVMe PCIe 4.0"),
            ],
            "Expansion & Networking": [
                ("Network Ports", "2 × 2.5GbE RJ45 + 1 × Dedicated 1GbE IPMI"),
                ("PCIe Expansion", "2 × PCIe 5.0 / 4.0 Full-Height slots"),
            ],
            "Power & Chassis": [
                ("Power Supply", "500W Gold Quiet Fixed PSU (UPS recommended)"),
                ("Dimensions (W × H × D)", "8.3\" × 17.5\" × 18.9\" (210 × 445 × 480 mm)"),
                ("Weight (est.)", "24 lbs / 10.9 kg configured"),
                ("Typical Acoustics", "24–29 dBA (quieter than an office printer)"),
            ],
            "Management & Security": [
                ("Remote Mgmt", "Dedicated BMC / IPMI 2.0 HTML5 KVM"),
                ("Hardware Security", "TPM 2.0, Kensington lock slot, lockable front door"),
                ("Burn-in QA", "24-hour quiet-curve acoustic & MemTest86 validation"),
            ],
        },
        "compatibility": {
            "os_list": ["Windows Server 2022 / 2025 Essentials", "Ubuntu Server 24.04 LTS", "Proxmox VE 8.x", "TrueNAS SCALE", "Debian 12"],
            "rail_kit": "Freestanding desk/floor tower with rubberized anti-vibration feet",
            "power_req": "Standard 100–240V AC wall outlet (NEMA 5-15P cord included)",
            "transceivers": "Works with standard 1GbE / 2.5GbE office switches; optional 10GbE card",
            "ambient": "10°C – 32°C office room environment",
        },
        "in_the_box": [
            "Configured SB-T100 Studio tower server",
            "Magnetic dust filter + front security key",
            "Standard AC power cord + quick setup guide",
        ],
        "diagram": {
            "front_bays": 4,
            "front_layout": "tower-4bay",
            "front_callouts": [
                {"id": "f1", "label": "Slotted Quiet Intake", "detail": "High-surface-area acoustic bezel with washable magnetic dust filter."},
                {"id": "f2", "label": "4 × Vibration-Damped Bays", "detail": "Accessible behind lockable panel for quick drive additions."},
                {"id": "f3", "label": "Front Power & USB", "detail": "Discrete cobalt indicator bar, power switch, and 2 × USB 3.2."},
            ],
            "rear_callouts": [
                {"id": "r1", "label": "Dedicated IPMI Port", "detail": "Lets your IT provider reboot and troubleshoot without driving onsite."},
                {"id": "r2", "label": "Dual 2.5GbE LAN", "detail": "Modern multi-gigabit copper ports with failover bonding."},
                {"id": "r3", "label": "PCIe Expansion Slots", "detail": "Add a 10GbE SFP+ card or entry workstation GPU if needed."},
                {"id": "r4", "label": "500W Gold Quiet PSU", "detail": "Whisper-quiet fan curve designed for shared workspaces."},
            ],
        },
        "config": {
            "cpu": [
                {"id": "e-2436", "label": "Intel Xeon E-2436 (6C / 12T)", "delta": 0, "watts": 0, "cores": 6},
                {"id": "e-2468", "label": "Intel Xeon E-2468 (8C / 16T)", "delta": 320, "watts": 15, "cores": 8},
            ],
            "ram": [
                {"id": "32gb", "label": "32 GB DDR5-4800 ECC", "delta": 0, "watts": 10},
                {"id": "64gb", "label": "64 GB DDR5-4800 ECC", "delta": 260, "watts": 16},
                {"id": "128gb", "label": "128 GB DDR5-4800 ECC", "delta": 620, "watts": 28},
            ],
            "boot": [
                {"id": "boot-480", "label": "2 × 480 GB M.2 NVMe (RAID 1 OS Mirror)", "delta": 0, "watts": 8},
                {"id": "boot-192", "label": "2 × 1.92 TB M.2 NVMe (RAID 1)", "delta": 420, "watts": 10},
            ],
            "storage": [
                {"id": "st-2x4", "label": "2 × 4 TB Enterprise SATA HDD (RAID 1 mirror)", "delta": 0, "watts": 16, "bays": 2},
                {"id": "st-4x8", "label": "4 × 8 TB Enterprise SATA HDD (32 TB raw)", "delta": 720, "watts": 32, "bays": 4},
                {"id": "st-2x192", "label": "2 × 1.92 TB Enterprise SATA SSD", "delta": 490, "watts": 12, "bays": 2},
            ],
            "network": [
                {"id": "nic-25gbe-c", "label": "Onboard Dual 2.5GbE RJ45", "delta": 0, "watts": 0},
                {"id": "nic-10g", "label": "Add Dual 10GbE RJ45 PCIe NIC", "delta": 240, "watts": 12},
            ],
            "psu": [
                {"id": "psu-500q", "label": "500W Gold Quiet Fixed PSU", "delta": 0, "watts": 0},
            ],
        },
        "compatibility_rules": [],
    },
]

# Attach shared warranty and deployment options metadata to each server lookup
SERVER_BY_SLUG = {s["slug"]: s for s in SERVERS}
WORKLOAD_FILTERS = [
    "Virtualization",
    "AI Workloads",
    "Storage",
    "Backup",
    "Business Applications",
]
FORM_FACTORS = [
    "1U Rackmount",
    "2U Rackmount",
    "4U Rackmount",
    "Mid-Tower",
]
CPU_FAMILIES = ["AMD EPYC", "Intel Xeon"]


def get_featured_servers():
    return [s for s in SERVERS if s["featured"]]


def get_server_by_slug(slug: str):
    return SERVER_BY_SLUG.get(slug)


def filter_servers(
    query: str = "",
    workload: str = "",
    form_factor: str = "",
    cpu_family: str = "",
    pricing_mode: str = "",
    stock_only: bool = False,
    min_ram: int = 0,
    sort_by: str = "recommended",
):
    results = list(SERVERS)
    q = (query or "").strip().lower()
    if q:
        def matches_query(s):
            haystack = " ".join([
                s["name"],
                s["sku"],
                s["tagline"],
                s["category"],
                s["form_factor"],
                s["cpu_family"],
                " ".join(s["workloads"]),
                " ".join(s["short_summary"].values()),
            ]).lower()
            return all(tok in haystack for tok in q.split())
        results = [s for s in results if matches_query(s)]

    if workload and workload != "all":
        results = [s for s in results if workload in s["workloads"]]

    if form_factor and form_factor != "all":
        results = [s for s in results if s["form_factor"] == form_factor]

    if cpu_family and cpu_family != "all":
        results = [s for s in results if s["cpu_family"] == cpu_family]

    if pricing_mode and pricing_mode != "all":
        results = [s for s in results if s["pricing_mode"] == pricing_mode]

    if stock_only:
        results = [s for s in results if s["stock_status"] == "in_stock"]

    if min_ram and min_ram > 0:
        results = [s for s in results if s["metrics"]["max_memory_gb"] >= min_ram]

    if sort_by == "price_asc":
        results.sort(key=lambda s: s["base_price"])
    elif sort_by == "price_desc":
        results.sort(key=lambda s: -s["base_price"])
    elif sort_by == "memory_desc":
        results.sort(key=lambda s: -s["metrics"]["max_memory_gb"])
    elif sort_by == "cores_desc":
        results.sort(key=lambda s: -s["metrics"]["base_cores"])
    elif sort_by == "name_asc":
        results.sort(key=lambda s: s["name"])
    else:
        results.sort(key=lambda s: s["popularity_rank"])

    return results


def serialize_server_card(server: dict) -> dict:
    """Return lightweight JSON-safe representation for catalog JS and compare."""
    return deepcopy({
        "id": server["id"],
        "slug": server["slug"],
        "sku": server["sku"],
        "name": server["name"],
        "tagline": server["tagline"],
        "category": server["category"],
        "form_factor": server["form_factor"],
        "rack_units": server["rack_units"],
        "cpu_family": server["cpu_family"],
        "featured": server["featured"],
        "workloads": server["workloads"],
        "primary_workload": server["primary_workload"],
        "image": server["image"],
        "image_alt": server["image_alt"],
        "pricing_mode": server["pricing_mode"],
        "base_price": server["base_price"],
        "price_display": server["price_display"],
        "price_note": server["price_note"],
        "stock_status": server["stock_status"],
        "stock_label": server["stock_label"],
        "lead_time_days": server["lead_time_days"],
        "popularity_rank": server["popularity_rank"],
        "short_summary": server["short_summary"],
        "metrics": server["metrics"],
        "specs": server["specs"],
        "compatibility": server["compatibility"],
    })
