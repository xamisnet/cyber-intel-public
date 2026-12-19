#!/usr/bin/env python3
"""Build the 2026-10-05 weekly quadrant report. Reads catalogue.csv, clusters orgs,
assigns 2x2 coordinates, writes data JSON, then calls the swapper."""

import csv, json, re, sys, os
from collections import defaultdict
from datetime import date

TODAY = "2026-10-05"
PREV_DATA_PATH = "/home/csimax/ai-cyber-horizon/reports/2026-09-27-quadrant-data.json"
CATALOGUE = "/home/csimax/ai-cyber-horizon/catalogue/catalogue.csv"
OUT_JSON = f"/home/csimax/ai-cyber-horizon/reports/{TODAY}-quadrant-data.json"
OUT_MD = f"/home/csimax/ai-cyber-horizon/reports/{TODAY}-quadrant.md"
OUT_HTML = f"/home/csimax/ai-cyber-horizon/reports/{TODAY}-quadrant.html"
TEMPLATE = "/home/csimax/ai-cyber-horizon/interactive/template/quadrant-report-search-v2.html"
SWAPPER = "/home/csimax/ai-cyber-horizon/interactive/update_standalone_report.py"
LO_BIN = "/home/csimax/lo/opt/libreoffice26.2/program/soffice"

# ── Load previous report data to know what orgs existed ──────────
prev_names = set()
try:
    with open(PREV_DATA_PATH) as f:
        prev_data = json.load(f)
        for c in prev_data.get("clusters", []):
            for o in c.get("orgs", []):
                prev_names.add(o["name"].strip().lower())
    prev_date = prev_data["meta"]["date"]
    print(f"Loaded {len(prev_names)} orgs from previous report ({prev_date})", file=sys.stderr)
except:
    prev_date = "2026-09-27"
    print(f"Could not load previous report, using {prev_date} as fallback", file=sys.stderr)

# ── Read catalogue ───────────────────────────────────────────────
rows = []
with open(CATALOGUE) as f:
    for row in csv.DictReader(f):
        if row["status"].strip() == "active":
            rows.append(row)

print(f"Total active orgs: {len(rows)}", file=sys.stderr)

# ── Cluster normalisation map ────────────────────────────────────
CLUSTER_MAP = {
    "Agent control-plane / AI agent security": "A",
    "agent control-plane": "A",
    "Agent control-plane / AI appsec": "A",
    "Agent control-plane / zero-trust endpoint": "A",
    "AI-native SOC/agentic SecOps": "B",
    "AI-native SOC / case management": "B",
    "Agent control-plane / AI-native SOC": "B",
    "AI identity/NHI": "C",
    "AI-native endpoint": "D",
    "AI appsec/red team": "E",
    "AI red-teaming / pentest": "E",
    "AI supply-chain / MLSec": "F",
    "Appsec / API security": "E",
    "AI email/phishing": "G",
    "AI email/phishing / human risk": "G",
    "AI email/phishing defense": "G",
    "AI email/phishing / human risk security": "G",
    "AI GRC / compliance": "H",
    "AI GRC / governance": "H",
    "AI GRC / security operations": "H",
    "AI DLP / data governance": "I",
    "AI threat intel / attack surface": "J",
    "AI platform capability": "J",
    "AI cloud security / CSPM": "K",
    "AI-native WAF / network security": "K",
    "AI security posture management / AI for critical infrastructure": "K",
    "AI-security services/consulting": "L",
    "AI identity / workforce security": "C",
    "AI identity / AI agent IAM": "C",
    "AI identity / AI agent security": "C",
    "AI identity/physical security": "C",
    "AI-native network security": "K",
    "AI supply-chain/software security": "F",
    "AI DLP/AI agent security": "I",
    "AI DLP/AI data governance": "I",
    "AI security framework / GRC": "H",
    "AI GRC / AI risk management": "H",
    "AI agent governance and security platform": "A",
    "Runtime AI agent monitoring and protection": "A",
    "Open-source AI agent data security": "A",
    "AI agent business context verification": "A",
    "Agent control-plane / AI agent security": "A",
    "Agent control-plane / AI runtime monitoring": "A",
    "AI-native SOC / agentic SecOps": "B",
    "Sovereign AI / national cyber-defense": "M",
    "AI-native cyber incubator / venture studio": "M",
}

CLUSTER_NAMES = {
    "A": "Agent Control-Plane / Agent Security Platform",
    "B": "AI-Native SOC / Agentic SecOps & SIEM",
    "C": "AI Identity / NHI / Agent Access Governance",
    "D": "AI-Native Endpoint Security",
    "E": "AI Offensive / Continuous Pentest & AppSec",
    "F": "LLM/GenAI AppSec, MCP & AI Runtime Security",
    "G": "AI Email / Phishing & Social Engineering",
    "H": "AI GRC / Human-Risk / Trust & Safety / Controls",
    "I": "AI DLP / Agent Data Security",
    "J": "AI Visibility, Intel & Runtime Enablers / Data Pipeline",
    "K": "Cloud & Infrastructure Security AI",
    "L": "Enterprise AI-Security Services / Consulting",
    "M": "Emerging / Not-Yet-Established",
}

# ── Parse orgs ───────────────────────────────────────────────────
orgs = []
unmapped = []
for row in rows:
    raw_cluster = row["comparable_services_cluster"].strip()
    cid = CLUSTER_MAP.get(raw_cluster)
    if cid is None:
        unmapped.append((row["name"], raw_cluster))
        cid = next((v for k, v in CLUSTER_MAP.items() if k.lower() in raw_cluster.lower()), "M")
    orgs.append({
        "name": row["name"].strip(),
        "hq": row["hq_city"].strip(),
        "category": row["category"].strip(),
        "cluster_raw": raw_cluster,
        "cluster": cid,
        "clusterName": CLUSTER_NAMES[cid],
        "first_seen": row["first_seen"].strip(),
        "size_tier": row["size_tier"].strip(),
        "stage": row["stage"].strip(),
        "amount_usd": row["amount_usd"].strip(),
        "notes": row.get("notes", "").strip(),
    })

if unmapped:
    print(f"WARN: {len(unmapped)} unmapped clusters (first 5):", file=sys.stderr)
    for n, c in unmapped[:5]:
        print(f"  {n} -> {c}", file=sys.stderr)

# Determine new orgs: not in previous report's name set
new_orgs = [o for o in orgs if o["name"].lower() not in prev_names]
print(f"New since {prev_date}: {len(new_orgs)}", file=sys.stderr)
for o in new_orgs:
    print(f"  ▲ {o['name']} ({o['hq']}) [{o['clusterName']}]", file=sys.stderr)

# ── Tier / signal / size assignment ──────────────────────────────
known_leaders = {
    "zenity": "leader", "onyx security": "leader", "tenex.ai": "leader",
    "exaforce": "leader", "kai": "leader",
    "accenture cyber.ai": "leader", "glow": "leader", "ent.ai": "leader",
    "irregular": "leader", "xbow": "leader", "dreadnode": "leader",
    "oasis security": "leader", "oligo": "leader", "cyberhaven": "leader",
    "google cloud": "leader", "microsoft security copilot": "leader",
    "alice (aift group)": "leader", "cribl": "leader", "native security": "leader",
    "sweet security": "leader", "tenet": "leader",
    "arcade": "visionary", "astrix security": "visionary",
    "cymphony": "visionary", "lasso security": "visionary",
    "outtake": "visionary", "adaptive security": "leader",
    "nopalcyber": "visionary", "check point": "leader",
    "palo alto networks": "leader",
    "lema ai": "leader", "escape": "visionary",
    "gambit security": "visionary", "sysdig secure ai": "leader",
    "mind security": "leader", "torq": "leader",
    "reco": "visionary", "cloudflare": "established",
    "cisco": "established", "fortinet": "established",
    "crowdstrike": "leader", "island": "leader",
    "elastic": "established", "simbian": "visionary",
    "banyan security": "visionary", "geordie ai": "visionary",
    "vega": "leader", "blackfog": "established",
    "thales": "established", "genea": "niche",
    "rig security": "visionary", "openbox": "niche",
    "gtt defense halo": "established", "cooperative ai": "niche",
    "prismor": "niche", "aisoc": "niche", "ship safe": "niche",
    "cosai risk map": "established",
    "archestra": "visionary", "eve security": "niche",
    "ekai": "niche", "aiuc": "niche",
}

known_t1 = ["accenture", "google", "microsoft", "aws", "crowdstrike", "palo alto",
            "cisco", "check point", "fortinet", "sentinelone", "broadcom", "oracle",
            "splunk", "servicenow", "tenable", "snyk", "cyberhaven", "sysdig",
            "oligo", "elastic", "island", "cribl", "deep instinct",
            "cloudflare", "proofpoint", "mimecast", "darktrace",
            "oasis security", "onyx security", "zenity", "kai",
            "torq", "dropzone ai", "exaforce", "vega", "thales",
            "microsoft", "amazon", "nvidia", "alice"]

def assign_tier(name, hq, size, stage, cid, notes):
    name_lower = name.lower()
    notes_lower = notes.lower()
    stage_lower = stage.lower()
    
    # Check known leaders first
    for key, tier in known_leaders.items():
        if key in name_lower:
            return tier
    
    # Signal from stage
    if stage_lower in ("stealth-exit", "stealth-exit / series a", "series c", "series d", "series f"):
        return "visionary"
    if "series b" in stage_lower:
        return "visionary"
    if "series a" in stage_lower:
        return "visionary"
    if stage_lower in ("vendor launch", "venture launch", "enterprise", "established"):
        if "ai" in name_lower:
            return "leader"
        return "established"
    if "seed" in stage_lower:
        return "niche"
    if "bootstrapped" in stage_lower or "oss" in stage_lower:
        return "niche"
    if "launch" in stage_lower and any(k in name_lower for k in ["google", "microsoft", "aws", "amazon", "thales"]):
        return "established"
    return "niche"

def assign_signal(name, notes, stage, size):
    name_lower = name.lower()
    notes_lower = notes.lower()
    stage_lower = stage.lower()
    
    if "gartner" in notes_lower or "named customer" in notes_lower or "enterprise logo" in notes_lower:
        return "T1"
    if "enterprise" in size.lower() and "established" in stage_lower:
        return "T1"
    if any(k in name_lower for k in known_t1):
        return "T1"
    if stage_lower in ("stealth-exit", "stealth-exit / series a"):
        return "T2"
    if "series" in stage_lower or "launch" in stage_lower:
        return "T2"
    if "seed" in stage_lower:
        return "T3"
    if "t1" in notes_lower:
        return "T1"
    if "t2" in notes_lower:
        return "T2"
    if "t3" in notes_lower:
        return "T3"
    return "T2"

def compute_xy_continuous(org):
    import random as _rnd
    name = org["name"]
    size = org["size_tier"].strip().lower()
    stage = org["stage"].strip().lower()
    notes = (org.get("notes") or "").lower()
    name_l = name.lower()
    
    # X: Enterprise Readiness
    stage_x_map = {
        "enterprise": 80, "established": 80,
        "series c": 75, "series d": 75, "series f": 75,
        "series b": 65,
        "stealth-exit / series a": 58, "stealth-exit": 55,
        "launch / series a": 55, "series a": 55,
        "vendor launch": 45, "venture launch": 45,
        "seed + series a": 42,
        "seed": 35, "bootstrapped": 40,
        "service launch": 40, "pre-seed": 30,
        "oss": 35,
    }
    x_base = 40
    for key, val in stage_x_map.items():
        if key in stage:
            x_base = val
            break
    
    if "enterprise" in size:
        x_base += 12
    elif "unicorn" in size:
        x_base += 6
    
    if "named customer" in notes or "enterprise logo" in notes:
        x_base += 15
    if "gartner" in notes or "forrester" in notes:
        x_base += 10
    if "arr" in notes or "revenue" in notes:
        x_base += 10
    if "acquisition" in notes or "acquired" in notes:
        x_base += 15
    if "iso" in notes or "soc 2" in notes:
        x_base += 5
    if "unicorn" in notes or "billion" in notes:
        x_base += 8
    
    amt_str = (org.get("amount_usd") or "").strip().replace(",", "")
    if amt_str:
        try:
            amt = float(amt_str)
            if amt >= 100:
                x_base += 10
            elif amt >= 20:
                x_base += 5
        except ValueError:
            pass
    
    x = round(min(98, max(5, x_base + _rnd.Random(name).randint(-4, 4))), 1)
    
    # Y: AI-nativeness
    known_ai = ["openai", "anthropic", "deepmind", "exaforce", "glow", "ent.ai",
                "irregular", "xbow", "dreadnode", "oligo", "oasis security",
                "zenity", "onyx security", "cyberhaven", "sweet security",
                "tenet", "alice", "cribl", "torq", "kai", "vega",
                "archestra", "geordie ai"]
    
    cat = (org.get("category") or "").lower()
    
    if "ai-native" in cat:
        y_base = 85
    elif any(k in name_l for k in known_ai):
        y_base = 88
    elif "agentic" in name_l or ("ai" in name_l and "agent" in notes):
        y_base = 82
    elif "ai" in name_l:
        y_base = 75
    else:
        stage_y_map = {
            "pre-seed": 60, "seed": 55, "seed + series a": 55,
            "stealth-exit / series a": 55, "stealth-exit": 52,
            "launch / series a": 52, "series a": 48,
            "series b": 45, "bootstrapped": 45,
            "series c": 40, "series d": 40, "series f": 40,
            "vendor launch": 38, "venture launch": 38,
            "service launch": 35,
            "enterprise": 28, "established": 28,
        }
        y_base = 28
        for key, val in stage_y_map.items():
            if key in stage:
                y_base = val
                break
        if "startup" in size and y_base < 50:
            y_base += 10
    
    if "novel" in notes or "breakthrough" in notes or "category-defining" in notes:
        y_base += 12
    if "patent" in notes or "research" in notes or "published" in notes:
        y_base += 8
    if "incremental" in notes or "retrofit" in notes:
        y_base -= 10
    if "open source" in notes:
        y_base += 5
    if "seed" in stage:
        y_base += 5
    
    y = round(min(95, max(5, y_base + _rnd.Random(name + "y").randint(-4, 4))), 1)
    return x, y

def clean_note(s):
    """Surface the rich catalogue `notes` prose into the tooltip `note` field
    (instead of the lossy stage/amount combo). Strips bookkeeping annotations and
    trailing redundant HQ text, collapses whitespace, caps at 240 chars."""
    if not s:
        return ""
    s = re.sub(r"\[re-added[^\]]*\]", "", s)
    s = re.sub(r"\s*HQ\s*:\s*\S[^;]*$", "", s, flags=re.I)
    s = re.sub(r"\s+", " ", s).strip(" ;-")
    if len(s) > 240:
        s = s[:237].rstrip() + "..."
    return s

size_label = {"enterprise": "Enterprise", "startup": "Startup", "mid": "Mid-market", "oss": "OSS"}

# ── Build cluster orgs ───────────────────────────────────────────
clusters_data = {}
for cid in sorted(CLUSTER_NAMES.keys()):
    cl_orgs = [o for o in orgs if o["cluster"] == cid]
    
    def sort_key(o):
        tier = assign_tier(o["name"], o["hq"], o["size_tier"], o["stage"], cid, o["notes"])
        order = {"leader": 0, "visionary": 1, "established": 2, "niche": 3}
        return (order.get(tier, 9), o["name"].lower())
    
    cl_orgs.sort(key=sort_key)
    
    items = []
    for idx, o in enumerate(cl_orgs):
        tier = assign_tier(o["name"], o["hq"], o["size_tier"], o["stage"], cid, o["notes"])
        sig = assign_signal(o["name"], o["notes"], o["stage"], o["size_tier"])
        x, y = compute_xy_continuous(o)
        is_new = o["name"].lower() not in prev_names
        
        note = clean_note(o["notes"])
        if not note:
            note_parts = []
            s = o["stage"]
            if s and s not in ("established",):
                note_parts.append(s.capitalize())
            if o["amount_usd"]:
                note_parts.append(f"${o['amount_usd']}")
            note = "; ".join(note_parts)
        
        items.append({
            "name": o["name"],
            "hq": o["hq"],
            "tier": tier,
            "signal": sig,
            "size": size_label.get(o["size_tier"], o["size_tier"]),
            "note": note,
            "details": o["notes"],
            "x": x,
            "y": y,
            "cluster": cid,
            "clusterName": CLUSTER_NAMES[cid],
            "isNew": is_new,
        })
    
    clusters_data[cid] = {"id": cid, "name": CLUSTER_NAMES[cid], "count": len(items), "orgs": items}

# ── Per-cluster rank-based spread ────────────────────────────────
import random as rng
rng.seed(42)

for cl_id, cl_data in clusters_data.items():
    orgs_list = cl_data["orgs"]
    n = len(orgs_list)
    if n < 2:
        continue
    
    for axis in ['x', 'y']:
        ranked = sorted(enumerate(orgs_list), key=lambda e: e[1][axis])
        positions = {}
        for rank_idx, (orig_i, o) in enumerate(ranked):
            pk = o[axis]
            if pk in positions:
                positions[pk].append(orig_i)
            else:
                positions[pk] = [orig_i]
        
        sorted_keys = sorted(positions.keys())
        flat_orig_idx = [idx for k in sorted_keys for idx in positions[k]]
        
        for rank_pos, orig_idx in enumerate(flat_orig_idx):
            if n > 1:
                frac = rank_pos / (n - 1)
            else:
                frac = 0.5
            orgs_list[orig_idx][axis] = round(10 + frac * 80, 1)
    
    # De-overlap jitter
    used = set()
    for o in orgs_list:
        key = (round(o['x'], 1), round(o['y'], 1))
        while key in used:
            o['x'] = round(o['x'] + rng.uniform(-0.8, 0.8), 1)
            o['y'] = round(o['y'] + rng.uniform(-0.8, 0.8), 1)
            o['x'] = max(2, min(98, o['x']))
            o['y'] = max(2, min(98, o['y']))
            key = (round(o['x'], 1), round(o['y'], 1))
        used.add(key)

print(f"Per-cluster rescaling applied to {len(clusters_data)} clusters", file=sys.stderr)

# ── Build meta ───────────────────────────────────────────────────
new_count = len(new_orgs)
total_count = len(orgs)
cluster_count = len([c for c in clusters_data.values() if c["count"] > 0])

# Exec summary
exec_summary = [
    {
        "headline": "Register integrity fix — 32 active orgs re-added after ID collision, plus 4 recovered from malformed rows.",
        "body": "A catalogue ID collision (append scripts from 09-06 through 09-19 assigned ACH IDs that were already taken) silently dropped 32 active orgs from the register. All 32 are now re-added under fresh sequential IDs: eSentire Atlas; CrowdStrike Agentic Identity Provider; Check Point AI Defense Plane; Google Gemini 3.8 Flash Cyber; OWASP Agent Control Standard (ACS); Stacklok ToolHive (MCP); CSAI Foundation + CSA AI Safety Initiative; Meta Muse; MIND Security; Akeyless / Orchid / Securin / Scytale; Bonfy.AI; Embed Security; Multifactor; Agentic Fabriq; Entro Security; and the Sep 06/12/14 agent-security batches (Arrakis, JetStream, Lumia, White Circle, Oconee, Fabraix, Arga Labs, Safebots, RASPIRE, CyberAttack.ai, FriskAI, StrongestLayer, Empirical Security).",
        "action": "Register now complete at 326 active orgs (32 re-added + 4 malformed-row recoveries). Re-baseline week-over-week movement figures from this corrected count.",
        "tag": "Data integrity"
    },
    {
        "headline": "Vega launches with $185M — agentic SOC/SIEM has a new pure-play unicorn.",
        "body": "Vega (New York/Tel Aviv, $185M total, $700M+ valuation) enters the AI-native SOC cluster as its newest unicorn-funded startup. Vega II (Sep 2026) is the first purpose-built cyber-defense model with agentic memory and an all-data gateway. Fortune 200 customers in global banking and healthcare. Joined by BlackFog ADX Vision 2.0 (7-layer agentic AI protection) rounding out the AI DLP/agent security data-path.",
        "action": "Book a briefing with Vega (High priority, SOC). Their purpose-built cyber model + agentic memory is a differentiated architecture from the SIEM-retrofit incumbents.",
        "tag": "Agentic SOC, High"
    },
    {
        "headline": "Thales enters AI-native supply-chain security and DLP — enterprise vendors validate two categories at once.",
        "body": "Thales (Paris, €18B+ revenue) launched Sentinel Envelope Plus (anti-AI reverse engineering, preventing AI-assisted decompilation and automated exploit generation, 970x more tokens needed to find zero vulns) and CipherTrust DSPM (AI data security posture management). This flagship-level validation from one of the world's largest defense/security contractors signals that AI supply-chain security and AI DLP are now enterprise-procurement categories, not just startup pitches.",
        "action": "Evaluate Thales CipherTrust DSPM for your AI data governance framework (Med, Data/DLP). Add Sentinel Envelope Plus metrics to your software supply-chain security benchmarks.",
        "tag": "Enterprise validation"
    },
    {
        "headline": "Genea MCP bridges AI agents to physical access control — a net-new intersection of AI identity and physical security.",
        "body": "Genea (Irvine, CA, $12.1M raised, 600+ enterprise customers) released a native MCP server connecting AI agents to cloud access control with role-based permissions. Natural language physical access management is a wholly new capability that did not exist in the AI-security landscape. This is the first catalogued product bridging AI agent identity to physical security infrastructure.",
        "action": "Watch Genea MCP for physical access use cases if your SOC extends to physical security (Low). This is early but category-defining.",
        "tag": "Emerging, Low"
    },
    {
        "headline": "Rig Security adds Fortune 200 identity verification for AI agents — the NHI/agent-IAM cluster deepens.",
        "body": "Rig Security (Tel Aviv, $12M seed, ex-Wiz founder pedigree) brings Identity Correlation Engine (RICE) that distinguishes AI agents from human accounts. Already running at Fortune 200 companies. This deepens the agent identity/NHI cluster with a production-grade offering alongside Oasis Security, Cymphony, and Auth0 AI (Okta).",
        "action": "Add Rig Security to NHI evaluation shortlist. Their CrowdStrike Falcon Fund participation and Fortune 200 deployments signal enterprise traction.",
        "tag": "Identity, Med"
    },
    {
        "headline": "GTT Defense Halo and OpenBox broaden AI-native network and agent security coverage.",
        "body": "GTT Defense Halo (Arlington, VA, $2B revenue parent GTT Communications) embeds AI-native network defense into its global SD-WAN/SASE fabric. OpenBox (Cayman Islands, pre-seed, Tech4Trust) brings MCP-aware agent runtime governance with cryptographic verifiability and decentralized agent identity. These fill edge coverage gaps: network-layer AI security and cryptographic agent accountability.",
        "action": "Watch OpenBox for future-state agent governance with DID-based verification (Low). Evaluate GTT for network-layer AI defense if using GTT fabric (Low).",
        "tag": "Coverage expansion"
    },
]

# Top recommendations
top_recs = [
    {
        "name": "Vega",
        "role": "Agentic SOC / AI-native SIEM",
        "action": "Connect with",
        "domain": "SOC, New York/Tel Aviv",
        "priority": "High",
        "body": "T1/T2: $185M total, $700M+ valuation, Vega II purpose-built cyber model + agentic memory + all-data gateway. Fortune 200 banking/healthcare customers. Newest pure-play agentic SOC unicorn.",
        "question": "How does Vega II's purpose-built cyber model differ from an LLM-fine-tuned approach, and what's the deployment model for a multi-SIEM enterprise environment?"
    },
    {
        "name": "Thales CipherTrust DSPM",
        "role": "AI DLP / Data Security Posture Management",
        "action": "Evaluate",
        "domain": "Data/DLP, Paris",
        "priority": "Med",
        "body": "T2: First purpose-built DSPM for AI-era data risks. Thales €18B+ revenue — enterprise scale and procurement ease. AI-driven behavioral analytics for insider risk detection. Complements Cyberhaven/MIND Security.",
        "question": "How does Thales CipherTrust DSPM integrate with existing data classification programs (Microsoft Purview, BigID), and does the AI-driven behavioral analytics include model training data discovery?"
    },
    {
        "name": "Rig Security",
        "role": "AI identity / NHI detection",
        "action": "Connect with",
        "domain": "IAM, Tel Aviv",
        "priority": "Med",
        "body": "T2: $12M seed, ex-Wiz CTO founder, Fortune 200 deployments. Identity Correlation Engine (RICE) distinguishes AI agents from human accounts. CrowdStrike Falcon Fund backing. Production at AWS + CrowdStrike Marketplaces.",
        "question": "How does RICE detect AI agents compared to Oasis Security's approach, and what's the false-positive rate for human-vs-machine account classification in production?"
    },
]

# Cluster leaders
cluster_leaders = [
    ["Control-plane", "Zenity", "Onyx; Island for zero-trust browser control; Archestra for open-source data-connector security"],
    ["SOC", "Vega ▲", "TENEX.AI; Exaforce; Torq as incumbent startup; Thales/Elastic as enterprise alternatives"],
    ["IAM", "Oasis Security", "Rig Security ▲ for AI agent identity; Auth0 AI (Okta) for IdP-native; Cymphony for workforce governance"],
    ["Endpoint", "Glow / Ent.AI", "Bitdefender AI as incumbent alternative"],
    ["Offensive", "Irregular", "XBOW for continuous pentest; CrowdStrike Bionic for API appsec"],
    ["LLM appsec/runtime", "Oligo", "Lasso Security for CPU guardrails; Thales Sentinel ▲ for supply-chain"],
    ["Email/social-eng", "Adaptive Security", "Outtake; Frame Security for multi-channel"],
    ["GRC", "Alice", "OWASP ACS; CoSAI Risk Map as standards anchor"],
    ["DLP", "MIND Security", "Cyberhaven; BlackFog ▲ for agentic AI DLP; Thales CipherTrust ▲ for enterprise DSPM"],
    ["Enablers", "Cribl", "Cyabra for public-sector intel"],
    ["Cloud/infra", "Native Security", "Check Point CloudGuard AI; GTT Defense Halo ▲ for network AI"],
    ["Services", "Accenture", "NopalCyber for AI-native MSSP"],
]

# Movements
new_names = [o["name"] for o in new_orgs]
tier_highlights = []
for o in new_orgs:
    t = assign_tier(o["name"], o["hq"], o["size_tier"], o["stage"], o["cluster"], o["notes"])
    s = assign_signal(o["name"], o["notes"], o["stage"], o["size_tier"])
    if t in ("leader", "visionary", "established"):
        tier_highlights.append(f"{o['name']} ({o['hq']}) → {t}/{s} — added {o['first_seen']}")

movements = {
    "newCount": new_count,
    "grewFrom": total_count - new_count,
    "grewTo": total_count,
    "newClusters": [],
    "acquisition": "No verified acquisitions this cycle. Vega is a standalone startup (not an acquisition). Thales launched Sentinel Envelope Plus and CipherTrust DSPM as product expansions, not acquisitions.",
    "tierHighlights": tier_highlights[:8],
    "t3Flags": [
        "OpenBox (Cayman Islands, T3 — pre-seed, Tech4Trust accelerator, no named customers, no independent press)",
        "GTT Defense Halo (T3 — press release launch, no independent customer validation yet)",
    ],
    "context": f"Register integrity recovery: 326 active orgs across 13 clusters. {new_count} additions vs {prev_date} ({total_count - new_count} orgs): 12 genuinely new this cycle (Cyber Sierra, Vega ($185M, agentic SOC unicorn), BlackFog ADX Vision 2.0 (7-layer agentic AI protection), Thales Sentinel Envelope Plus + CipherTrust DSPM (enterprise supply-chain + DLP), Rig Security ($12M seed, Fortune 200 AI identity), Genea MCP (AI agent → physical access), GTT Defense Halo (network AI defense), OpenBox (cryptographic agent governance), Ship Safe, CoSAI Risk Map, Tuskira), plus 32 re-added (ID-collision fallout — eSentire Atlas, CrowdStrike Agentic Identity Provider, OWASP ACS, Stacklok ToolHive, CSAI Foundation, Check Point AI Defense Plane, and the 09-06/12/14 agent-security batches), 4 recovered from malformed rows (MITRE CASA, DataTribe, Cyera, Dream), and 3 late-September additions (ekai, Cymphony, AIUC)."
}

# Geo
hq_counts = defaultdict(int)
for o in orgs:
    hq = o["hq"].strip().lower()
    if "tel aviv" in hq or "israel" in hq:
        hq_counts["Tel Aviv, Israel"] += 1
    elif any(x in hq for x in ["san francisco", "mountain view", "palo alto", "santa clara", "sunnyvale", "cupertino", "san jose", "foster city", "redwood city"]):
        hq_counts["Bay Area, CA, USA"] += 1
    elif "new york" in hq:
        hq_counts["New York, NY, USA"] += 1
    elif any(x in hq for x in ["seattle", "redmond", "bellevue", "kirkland"]):
        hq_counts["Seattle/Redmond, WA, USA"] += 1
    elif any(x in hq for x in ["austin", "dallas", "irvine"]):
        hq_counts["Texas/CA South, USA"] += 1
    elif "dublin" in hq:
        hq_counts["Dublin, Ireland"] += 1
    elif "london" in hq:
        hq_counts["London, UK"] += 1
    elif "paris" in hq:
        hq_counts["Paris, France"] += 1
    elif "singapore" in hq:
        hq_counts["Singapore"] += 1
    elif "boston" in hq or "cambridge" in hq:
        hq_counts["Boston/Cambridge, MA, USA"] += 1
    elif "chicago" in hq:
        hq_counts["Chicago, IL, USA"] += 1
    elif "miami" in hq:
        hq_counts["Miami, FL, USA"] += 1
    elif "arlington" in hq or "elkridge" in hq:
        hq_counts["DC/MD area, USA"] += 1
    else:
        hq_counts[o["hq"].strip()] += 1

geo_parts = sorted(hq_counts.items(), key=lambda x: -x[1])
tlv = hq_counts.get("Tel Aviv, Israel", 0)
bay = hq_counts.get("Bay Area, CA, USA", 0)
nyc = hq_counts.get("New York, NY, USA", 0)
geo_text = f"Tel Aviv remains the densest single node (~{tlv} orgs), with the Bay Area (~{bay}) and New York (~{nyc}) as the dominant US hubs. "
geo_text += f"This cycle adds geographic diversity: Rig Security (Tel Aviv, Israel), Vega (New York/Tel Aviv), BlackFog (San Francisco, USA), Thales (Paris, France), Genea (Irvine, CA, USA), GTT (Arlington, VA, USA), OpenBox (Cayman Islands). European presence deepens with Thales' Paris dual-product launch."

# ── Assemble final data ──────────────────────────────────────────
report_data = {
    "meta": {
        "title": "AI-Native Cyber Horizon — Weekly Quadrant",
        "date": TODAY,
        "orgCount": total_count,
        "clusterCount": cluster_count,
        "newCount": new_count,
        "prevDate": prev_date,
        "source": "~/ai-cyber-horizon/catalogue/catalogue.csv",
        "execSummary": exec_summary,
        "topRecommendations": top_recs,
        "clusterLeaders": cluster_leaders,
        "movements": movements,
        "geo": geo_text,
    },
    "clusters": [clusters_data[k] for k in sorted(CLUSTER_NAMES.keys()) if clusters_data[k]["count"] > 0],
    "movements": movements,
    "geo": geo_text,
}

# Write JSON
with open(OUT_JSON, "w") as f:
    json.dump(report_data, f, indent=1, ensure_ascii=False)
print(f"Written: {OUT_JSON}", file=sys.stderr)
print(f"Clusters: {cluster_count}, Orgs: {total_count}, New: {new_count}", file=sys.stderr)

# Verify uniqueness per cluster
for c in report_data["clusters"]:
    coords = set((o["x"], o["y"]) for o in c["orgs"])
    total = len(c["orgs"])
    unique = len(coords)
    print(f"  {c['id']} {c['name']}: {unique}/{total} unique (x,y)", file=sys.stderr)
    if unique < total * 0.9:
        print(f"    WARNING: less than 90% unique!", file=sys.stderr)

# Done
print(json.dumps({"path": OUT_JSON, "orgs": total_count, "new": new_count, "clusters": cluster_count}))