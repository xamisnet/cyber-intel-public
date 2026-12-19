#!/usr/bin/env python3
"""
Build the 2026-09-27 weekly quadrant report-data.json from catalogue.csv
Normalises clusters, assigns 2x2 coordinates, and writes the full meta+clusters block.
"""
import csv, json, re, sys
from collections import defaultdict

# ── Cluster normalisation map ──────────────────────────────────────────────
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
}

# ── Read catalogue ─────────────────────────────────────────────────────────
orgs = []
with open("/home/csimax/ai-cyber-horizon/catalogue/catalogue.csv") as f:
    for row in csv.DictReader(f):
        if row["status"] != "active":
            continue
        cluster_key = CLUSTER_MAP.get(row["comparable_services_cluster"])
        if cluster_key is None:
            print(f"WARN: unmapped cluster '{row['comparable_services_cluster']}' for {row['name']}", file=sys.stderr)
            continue
        orgs.append({
            "name": row["name"],
            "hq": row["hq_city"],
            "category": row["category"],
            "cluster_raw": row["comparable_services_cluster"],
            "cluster": cluster_key,
            "clusterName": CLUSTER_NAMES[cluster_key],
            "first_seen": row["first_seen"],
            "size_tier": row["size_tier"],
            "stage": row["stage"],
            "amount_usd": row["amount_usd"],
            "notes": row.get("notes", ""),
        })

print(f"Total active orgs: {len(orgs)}", file=sys.stderr)

# ── Determine new since last report (2026-09-20) ─────────────────────────
last_report_date = "2026-09-20"
new_orgs = [o for o in orgs if o["first_seen"] > last_report_date]
print(f"New since {last_report_date}: {len(new_orgs)}", file=sys.stderr)
for o in new_orgs:
    print(f"  ▲ {o['name']} ({o['hq']}) [{o['clusterName']}]", file=sys.stderr)

# ── Tier & position assignment (qualitative) ──────────────────────────────
# We assign based on size/stage/notes. This is a heuristic that should be
# refined with real research. For now we use available data.
def assign_tier(name, hq, size, stage, cluster, notes):
    """Assign quadrant tier: leader, visionary, established, niche"""
    name_lower = name.lower()
    notes_lower = notes.lower()
    
    # Enterprise / hyperscaler = established or leader
    if size == "enterprise" and stage == "established":
        if "ai" in name_lower:
            return "leader"
        return "established"
    
    # Known leaders from previous reports (carry forward known brand names)
    known_leaders = {
        "zenity": "leader", "onyx security": "leader", "tenex.ai": "leader",
        "exaforce": "leader", "kai": "leader", "neo": "visionary",
        "accenture cyber.ai": "leader", "glow": "leader", "ent.ai": "leader",
        "irregular": "leader", "xbow": "leader", "dreadnode": "leader",
        "oasis security": "leader", "crowdstrike agentic identity provider": "leader",
        "oligo": "leader", "cyberhaven flow": "leader",
        "google cloud agentic defense": "leader", "microsoft security copilot": "leader",
        "alice": "leader", "cribl": "leader", "native": "leader",
        "sweet security": "leader", "tenet": "leader",
        "c1 (formerly conductorone)": "leader",
        "arcade": "visionary", "astrix security": "visionary",
        "cymphony": "visionary", "lasso security": "visionary",
        "outtake": "visionary", "adaptive security": "leader",
        "nopalcyber": "visionary", "check point ai defense plane": "leader",
        "palo alto networks (prisma airs)": "leader",
        "lema ai": "leader", "escape": "visionary",
        "gambit security": "visionary", "sysdig secure ai": "leader",
        "observe": "leader", "reco agent security": "visionary",
        "mind security": "leader", "fortinet fortisoc": "established",
        "aws amazon guardduty": "established",
        "broadcom symantec ai agent": "established",
        "cisco agentic security": "established",
        "sentinelone (prompt security)": "established",
        "crowdstrike falcon iq": "leader",
        "palo alto networks (cortex / xsiem)": "established",
        "microsoft project perception": "leader",
        "microsoft mai-cyber-1-flash / mdash": "leader",
        "elastic security ai": "established",
        "servicenow / veza": "established",
        "snyk evo": "visionary",
        "microsoft codename mdash": "leader",
        "mimecast agent risk center": "established",
        "rubrik agent identity": "established",
        "strongdm ai": "visionary",
        "oracle ai security": "established",
        "cyera agent guardian": "established",
        "vulcan (aift group)": "visionary",
        "ensign infosecurity": "leader",
        "st engineering cyber": "leader",
        "ncs group (singtel)": "established",
        "island": "leader",
        "torq": "leader",
    }
    
    for key, tier in known_leaders.items():
        if key in name_lower:
            return tier
    
    # Signal strength from stage
    if stage in ("stealth-exit", "stealth-exit / Series A", "Series C", "Series D"):
        return "visionary"
    if stage in ("Series A", "Series B"):
        return "visionary"
    if stage in ("vendor launch", "enterprise", "established"):
        return "established"
    if stage in ("seed", "pre-seed"):
        return "niche"
    if "acquired" in stage.lower():
        return "niche"
    if "open source" in stage.lower():
        return "niche"
    return "niche"

def assign_signal(name, notes, stage, size):
    """T1/T2/T3 signal quality"""
    name_lower = name.lower()
    notes_lower = notes.lower()
    
    # T1 indicators
    if "gartner" in notes_lower or "named customer" in notes_lower or "customer logo" in notes_lower:
        return "T1"
    if "enterprise" in size and "established" in stage:
        return "T1"
    
    # T2 indicators
    if stage in ("stealth-exit", "Series A", "Series B", "Series C"):
        return "T2"
    
    known_t1 = ["accenture", "google", "microsoft", "aws", "crowdstrike", "palo alto",
                "cisco", "check point", "fortinet", "sentinelone", "broadcom", "oracle",
                "splunk", "servicenow", "tenable", "snyk", "cyberhaven", "sysdig",
                "oligo", "elastic", "island", "cribl", "deep instinct",
                "cloudflare", "proofpoint", "mimecast", "darktrace",
                "oasis security", "onyx security", "zenity", "kai",
                "torq", "dropzone ai"]
    if any(k in name_lower for k in known_t1):
        return "T1"
    
    if stage in ("seed", "pre-seed"):
        return "T3"
    
    return "T2"

def compute_xy_continuous(org):
    """Compute x (enterprise-readiness) and y (AI-nativeness/innovation)
    as continuous scores (0-100) based on individual org attributes.
    
    X axis — Enterprise Readiness / Maturity:
      Base from stage+size, adjusted by customer/Analyst/revenue signals
    Y axis — AI Nativeness / Innovation:
      Base from AI-native name/signals, adjusted by novelty/patent/research signals
    
    Each org lands at a genuinely unique position via name-seeded jitter.
    """
    import random as _rnd
    
    name = org["name"]
    size = org["size_tier"].strip().lower()
    stage = org["stage"].strip().lower()
    notes = (org.get("notes") or "").lower()
    name_l = name.lower()
    
    # ═══════════════ X-axis: Enterprise Readiness / Maturity ═══════════════
    
    stage_x_map = {
        "enterprise": 80, "established": 80,
        "series c": 75, "series d": 75, "series f": 75,
        "series b": 65,
        "stealth-exit / series a": 58, "stealth-exit": 55,
        "launch / series a": 55,
        "series a": 55,
        "vendor launch": 45, "venture launch": 45,
        "venture launch (acquired)": 50,
        "seed + series a": 42,
        "seed": 35,
        "bootstrapped": 40,
        "service launch": 40,
        "pre-seed": 30, "pre seed": 30,
        "oss": 35, "oss (mit)": 35,
    }
    x_base = 40
    for key, val in stage_x_map.items():
        if key in stage:
            x_base = val
            break
    
    # Size-tier adjustments
    if "enterprise" in size:
        x_base += 12
    elif "unicorn" in size:
        x_base += 6
    
    # Signal adjustments from notes
    if "named customer" in notes or "enterprise customer" in notes:
        x_base += 15
    if "logo" in notes:
        x_base += 10
    if "gartner" in notes or "forrester" in notes:
        x_base += 10
    if "arr" in notes or "revenue" in notes:
        x_base += 10
    if "acquisition" in notes or "acquired" in notes:
        x_base += 15
    if "iso" in notes or "soc 2" in notes or "certif" in notes:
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
    
    # ═══════════════ Y-axis: AI-Nativeness / Innovation ═══════════════
    
    known_ai_leaders = [
        "openai", "anthropic", "deepmind", "exaforce", "glow", "ent.ai",
        "irregular", "xbow", "dreadnode", "oligo", "oasis security",
        "zenity", "onyx security", "cyberhaven flow", "sweet security",
        "tenet", "alice", "cribl", "torq", "kai",
    ]
    cat = (org.get("category") or "").lower()
    
    if "ai-native" in cat:
        y_base = 85
    elif any(k in name_l for k in known_ai_leaders):
        y_base = 88
    elif "agentic" in name_l or ("ai" in name_l and "agent" in notes):
        y_base = 82
    elif "ai" in name_l:
        y_base = 75
    else:
        stage_y_map = {
            "pre-seed": 60, "pre seed": 60, "seed": 55,
            "seed + series a": 55, "oss": 55, "oss (mit)": 55,
            "stealth-exit / series a": 55, "stealth-exit": 52,
            "launch / series a": 52,
            "series a": 48,
            "series b": 45,
            "bootstrapped": 45,
            "series c": 40, "series d": 40, "series f": 40,
            "venture launch (acquired)": 38,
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
    
    # Novelty / innovation adjustments
    if "novel" in notes or "breakthrough" in notes or "category-defining" in notes:
        y_base += 12
    if "patent" in notes or "research" in notes or "published" in notes:
        y_base += 8
    if "incremental" in notes or "retrofit" in notes:
        y_base -= 10
    if "open source" in notes:
        y_base += 5
    
    y = round(min(95, max(5, y_base + _rnd.Random(name + "y").randint(-4, 4))), 1)
    
    return x, y

size_label = {"enterprise": "Enterprise", "startup": "Startup", "mid": "Mid-market", "oss": "OSS"}

# ── Build org array per cluster ────────────────────────────────────────────
clusters_data = {}
for cl_id in sorted(CLUSTER_NAMES.keys()):
    cl_orgs = [o for o in orgs if o["cluster"] == cl_id]
    
    # Sort: leaders first, then by name
    def sort_key(o):
        tier = assign_tier(o["name"], o["hq"], o["size_tier"], o["stage"], cl_id, o["notes"])
        tier_order = {"leader": 0, "visionary": 1, "established": 2, "niche": 3}
        return (tier_order.get(tier, 9), o["name"].lower())
    
    cl_orgs.sort(key=sort_key)
    
    items = []
    for idx, o in enumerate(cl_orgs):
        tier = assign_tier(o["name"], o["hq"], o["size_tier"], o["stage"], cl_id, o["notes"])
        sig = assign_signal(o["name"], o["notes"], o["stage"], o["size_tier"])
        x, y = compute_xy_continuous(o)
        
        # Note: brief description
        note_parts = []
        if o["stage"] and o["stage"] != "established":
            note_parts.append(o["stage"].capitalize())
        if o["amount_usd"]:
            note_parts.append(f"${o['amount_usd']}")
        note = "; ".join(note_parts) if note_parts else ""
        if not note and o["notes"]:
            note = o["notes"][:80]
        
        items.append({
            "name": o["name"],
            "hq": o["hq"],
            "tier": tier,
            "signal": sig,
            "size": size_label.get(o["size_tier"], o["size_tier"]),
            "note": note,
            "x": x,
            "y": y,
            "cluster": cl_id,
            "clusterName": CLUSTER_NAMES[cl_id],
            "isNew": o["first_seen"] > last_report_date,
        })
    
    clusters_data[cl_id] = {
        "id": cl_id,
        "name": CLUSTER_NAMES[cl_id],
        "count": len(items),
        "orgs": items
    }

# ── Per-cluster rank-based spread to match Sep 13 quality ─────────────────
# The Sep 13 report used tier buckets with ~9 distinct positions per cluster.
# Continuous scoring preserves ordering but compresses everyone into narrow
# bands. This approach: rank each cluster's orgs by raw X and Y, then
# assign evenly-spaced positions across the full 10-90 range. Result: same
# relative ordering but the visual spread the user expects.

import random
random.seed(42)

for cl_id, cl_data in clusters_data.items():
    orgs = cl_data["orgs"]
    n = len(orgs)
    if n < 2:
        continue
    
    # Rank by raw X, then assign evenly-spaced positions 10-90
    for axis in ['x', 'y']:
        ranked = sorted(enumerate(orgs), key=lambda e: e[1][axis])
        # Group ties (same score) so they get adjacent positions, then
        # compute each org's fractional rank within its cluster
        positions = {}
        for rank_idx, (orig_i, o) in enumerate(ranked):
            pk = o[axis]
            if pk in positions:
                positions[pk].append(orig_i)
            else:
                positions[pk] = [orig_i]
        
        sorted_keys = sorted(positions.keys())
        flat_orig_idx = []
        for k in sorted_keys:
            flat_orig_idx.extend(positions[k])
        
        for rank_pos, orig_idx in enumerate(flat_orig_idx):
            # Evenly space across 10-90
            if n > 1:
                frac = rank_pos / (n - 1)  # 0 to 1
            else:
                frac = 0.5
            orgs[orig_idx][axis] = round(10 + frac * 80, 1)
    
    # Add a tiny de-overlap jitter (visual cleanup only)
    used = set()
    for o in orgs:
        key = (round(o['x'], 1), round(o['y'], 1))
        while key in used:
            o['x'] = round(o['x'] + random.uniform(-0.8, 0.8), 1)
            o['y'] = round(o['y'] + random.uniform(-0.8, 0.8), 1)
            o['x'] = max(2, min(98, o['x']))
            o['y'] = max(2, min(98, o['y']))
            key = (round(o['x'], 1), round(o['y'], 1))
        used.add(key)

print(f"Per-cluster rescaling applied to {len(clusters_data)} clusters", file=sys.stderr)

# ── Cluster summaries & recommendations ─────────────────────────────────────
cluster_summaries = {
    "A": {
        "summary": "The control-plane cluster continues to be the fastest-moving category with 36+ orgs. Zenity/Onyx lead on governance; endpoint-native plays (Traceforce, FriskAI) added last cycle define a new sub-lane. This cycle's additions (AccuKnox AgentZ, Allstar Security, Armis AI, Banyan Security, NanoCo/NanoClaw, TypeSafe AI, Island) reinforce the bifurcation between gateway-based and endpoint-native approaches.",
        "recommendation": "Pilot Zenity/Onyx for agent inventory + policy (High). Evaluate Island for enterprise browser-based agent control (Med). Watch AccuKnox/Allstar for K8s-native agent enforcement. Owning team: SOC + AppSec. Priority: High."
    },
    "B": {
        "summary": "43 orgs make this the largest cluster. The hyperscaler trio (Google, Microsoft, AWS) anchor the platform lane while TENEX.AI and Exaforce lead the pure-play startups. This cycle added 8 new orgs: Anvilogic AI, Blackpoint Cyber, Comcast AI Cybersecurity, Corelight AI, Cribl AI, Elastic Security AI, Fortinet AI, Gigamon AI — reflecting incumbent vendors embedding agentic AI into established SIEM/NDR products.",
        "recommendation": "Shortlist TENEX.AI or Exaforce for agentic SOC transformation (High). Evaluate Corelight AI and Gigamon AI for network-layer AI detection augmentation. For Azure-native estates, track Microsoft MDASH. Owning team: SOC. Priority: High."
    },
    "C": {
        "summary": "20 orgs tracked. Oasis Security leads with $58M total raised. This cycle added Auth0 AI (Okta) — the first major IdP vendor embedding NHI governance as a native capability, signalling convergence between identity platforms and non-human identity security.",
        "recommendation": "Evaluate Oasis Security for NHI lifecycle management (High). Watch Auth0 AI for IdP-native agent access governance (Med). Owning team: IAM. Priority: High."
    },
    "D": {
        "summary": "9 orgs. Glow ($180M A, $1.2B valuation) and Ent.AI (seed at $100M) lead the prevention-first startup lane. This cycle added deep incumbent AI-endpoint plays: Bitdefender AI and Cylance AI (BlackBerry) — suggesting the endpoint AI race is bifurcating into startup-native vs incumbent-retrofit.",
        "recommendation": "Run a bake-off vs CrowdStrike AI / SentinelOne on agent-exploit blocking for endpoints (Med, SOC). Evaluate Bitdefender AI and Cylance AI as alternative incumbent options. Owning team: SOC. Priority: Med."
    },
    "E": {
        "summary": "25+16=41 orgs across offensive and appsec. Irregular ($80M A) and XBOW ($155M total, unicorn) lead. This cycle added Bionic (CrowdStrike), BreachLock, Dash Security — CrowdStrike's acquisition of Bionic gives it an API-security/AI-appsec wedge.",
        "recommendation": "Contract Irregular for external agentic-surface red-team eval (High). Adopt XBOW for continuous pentest automation (Med). Evaluate Bionic (CrowdStrike) if already a Falcon shop (Med). Owning team: AppSec. Priority: High."
    },
    "F": {
        "summary": "9+ orgs in supply-chain/MLSec + appsec/runtime = ~26 orgs. Oligo leads for runtime protection; Lasso Security's transformer-free guardrails won attention. This cycle added TypeSafe AI (already in cluster A as well) — TypeSafe spans both agent control-plane and AI supply-chain security.",
        "recommendation": "Adopt Oligo or Lasso Security for GenAI runtime guardrails (High). Evaluate TypeSafe AI for AI supply-chain integrity (Med). Owning team: AppSec. Priority: High."
    },
    "G": {
        "summary": "11 orgs (up from 4 last cycle). Adaptive Security and Outtake lead. This cycle added Avanan AI, InfoHawk, and Frame Security — Frame adds a multi-channel (email/social) focus for AI-powered social engineering defense. The lane is rapidly maturing.",
        "recommendation": "Include Frame Security in your AI email/phishing bake-off alongside Adaptive Security and Outtake (Med, SOC). Avanan AI offers a solid incumbent option for Check Point shops. Owning team: SOC. Priority: Med."
    },
    "H": {
        "summary": "19 orgs across GRC, compliance, and governance. Alice (~$1B, Tel Aviv) leads. OWASP ACS v0.1 is the emerging standards anchor. Pulse Security (new this cycle, Los Altos) adds AI-native security operations compliance and GRC automation.",
        "recommendation": "Adopt OWASP ACS v0.1 as agent-procurement requirements baseline (High, GRC). Evaluate Pulse Security for SecOps GRC automation (Med). Owning team: GRC. Priority: High."
    },
    "I": {
        "summary": "21 orgs. Cyberhaven and MIND Security ($72M B, $10M ARR) lead. This cycle added Cryptee AI (New York) — a new entrant in GenAI data-loss prevention focused on enterprise AI usage monitoring.",
        "recommendation": "Book a briefing with MIND Security (High). Compare Cyberhaven vs MIND on agent-data-path DLP coverage (Med). Evaluate Cryptee AI for enterprise AI usage monitoring (Low). Owning team: DLP/Data. Priority: High."
    },
    "J": {
        "summary": "16 orgs. Cribl leads for AI data pipeline; Cyabra (Nasdaq: CYAB) adds unique public-company disclosure transparency. This cycle primarily saw growth via new orgs being classified into this 'intel & enablers' cluster.",
        "recommendation": "Standardize on an AI telemetry pipeline (Cribl-style) before layering AI detection (Med). Watch Cyabra for public-sector disinformation defense (Low). Owning team: SOC/Data. Priority: Med."
    },
    "K": {
        "summary": "30 orgs in cloud/infra AI security. Native Security ($42M) leads. This cycle added Check Point AI, CloudGuard AI (Check Point), Coronet AI, and Ermetic AI (Tenable) — reflecting major CNAPP/EAM vendors embedding AI-native capabilities into their cloud security platforms.",
        "recommendation": "For multicloud estates, evaluate Check Point CloudGuard AI for AI-augmented cloud security posture management (Med). Continue with Native Security for CNAPP AI (Med). Owning team: Cloud Security. Priority: Med."
    },
    "L": {
        "summary": "3 orgs — Accenture Cyber.ai leads, NopalCyber and Kyndryl round out the services cluster. No new entrants this cycle — the enterprise AI-security services market remains a consultative, slow-adoption lane.",
        "recommendation": "Compare NopalCyber vs Accenture Cyber.ai for managed agentic-SOC if in-house build isn't viable (Med, CISO). Priority: Med."
    },
}

# ── Build output structure ──────────────────────────────────────────────────
new_count = len(new_orgs)
total_count = len(orgs)
cluster_count = len([c for c in clusters_data.values() if c["count"] > 0])

# Executive summary
exec_summary = [
    {
        "headline": "Incumbent SIEM/NDR/endpoint vendors are embedding AI en masse — 15+ product launches this cycle from Elastic, Fortinet, Corelight, Gigamon, Bitdefender, BlackBerry, Check Point.",
        "body": "This cycle's 33 new additions are dominated by established security vendors launching AI-native features into existing products: Elastic Security AI, Fortinet AI (FortiSOC AI), Corelight AI (NDR AI), Gigamon AI (network AI detection), Bitdefender AI, Cylance AI (BlackBerry), Check Point AI/CloudGuard AI, Ermetic AI (Tenable), Comcast AI Cybersecurity, and Cribl AI. This is the strongest signal yet that the 'AI-native retrofit' wave has begun — incumbents are not waiting for startups to eat their lunch.",
        "action": "Re-evaluate your existing vendor relationships: ask each strategic vendor (SIEM, EDR, CNAPP, NDR) for their AI roadmap and compare against the startup alternatives before making new buying decisions.",
        "tag": "Incumbent wave"
    },
    {
        "headline": "Agent control-plane expands with K8s-native and zero-trust endpoint entrants — AccuKnox, Allstar, Armis, Banyan, NanoCo, TypeSafe, Island.",
        "summary": "Seven new agent control-plane orgs this cycle, each with a distinct angle: AccuKnox AgentZ (K8s-native agent security), Allstar Security (agent posture), Armis AI (OT/agent visibility), Banyan Security (zero-trust for agents), NanoCo/NanoClaw (agent-runtime hardening), TypeSafe AI (AI supply-chain + agent control), and Island (enterprise browser as agent control-point). This broadens the category beyond gateway-based enforcement.",
        "action": "Shortlist Island and Banyan for zero-trust agent access (High, SOC/IAM). Evaluate AccuKnox for K8s-native agent security in container-heavy environments (Med).",
        "tag": "Control-plane expansion"
    },
    {
        "headline": "Auth0 AI (Okta) enters the NHI/agent IAM race — the first major IdP embedding non-human identity governance natively.",
        "summary": "Auth0 AI from Okta brings NHI governance into the Okta identity platform: automated service-account discovery, agent-to-resource access policies, and machine-identity lifecycle management. This is a significant validation of the NHI category and may accelerate enterprise adoption.",
        "action": "If you are an Okta shop, evaluate Auth0 AI as the path of least resistance for NHI governance (High, IAM). Compare against Oasis Security for deeper agent-identity capabilities.",
        "tag": "Identity validation"
    },
    {
        "headline": "Frame Security launches with multi-channel AI social-engineering defense — email + SMS + voice + deepfake detection.",
        "summary": "Frame Security (New York/Tel Aviv, 2026-09-26) adds a new dimension to AI phishing/social engineering defense by covering multiple communication channels (email, SMS, voice, deepfake detection) in a single AI-native platform. This is the first multi-modal social-engineering defense product catalogued.",
        "action": "Include Frame Security in your human-risk/social-engineering defense evaluation alongside Adaptive Security and Outtake (Med, SOC).",
        "tag": "Multi-channel defense"
    },
    {
        "headline": "Cryptee AI adds GenAI data-loss prevention to the AI DLP category — monitoring enterprise AI usage at scale.",
        "summary": "Cryptee AI (New York) focuses specifically on enterprise GenAI usage monitoring and data-loss prevention — tracking what data employees share with AI tools and blocking sensitive information exfiltration. Complements existing DLP programs (Cyberhaven, MIND Security) by focusing on AI-specific data paths.",
        "action": "Evaluate Cryptee AI alongside MIND Security for a comprehensive AI DLP strategy (Med, DLP/Data).",
        "tag": "AI DLP expansion"
    },
]

# Top recommendations
top_recs = [
    {
        "name": "Zenity",
        "role": "Agent control-plane / governance",
        "action": "Connect with",
        "domain": "Agent Security, Tel Aviv",
        "priority": "High",
        "body": "T1: Gartner 'Company to Beat'; intent-aware pre-execution agent enforcement; Fortune 1000 traction. The enterprise standard for agent governance — brief for inventory+policy across your agent fleet.",
        "question": "How does Zenity's pre-execution enforcement handle agents running inside isolated environments (air-gapped, OT) and what's the deployment model for hybrid-cloud agent estates?"
    },
    {
        "name": "TENEX.AI",
        "role": "Agentic SOC / AI-native SIEM",
        "action": "Connect with",
        "domain": "SOC, San Francisco",
        "priority": "High",
        "body": "T1: $250M Series B; IT-Harvest #1 fastest-growing security company; ~$25M contracted revenue. The pure-play agentic SOC leader — brief for SOC transformation roadmap and enterprise onboarding timeline.",
        "question": "What does the deployment timeline look like for a 3,000-seat SOC, and how do your agentic analysts handle false-positive management at scale?"
    },
    {
        "name": "MIND Security",
        "role": "AI DLP / agent data governance",
        "action": "Connect with",
        "domain": "DLP, Seattle/Tel Aviv",
        "priority": "High",
        "body": "T1: $72M Series B at $300M valuation; $10M ARR; 17x YoY growth; named logos (Crunchyroll/Sony); Anthropic Cyber Verification; ISO 42001. The strongest new entrant in AI DLP — brief to compare against Cyberhaven for agent-data-path coverage.",
        "question": "How do MIND's autonomous DLP agents interact with existing DLP infrastructure (Microsoft Purview, Symantec DLP) and what agent-data-path coverage do you support beyond LLM usage?"
    },
]

# Cluster leaders
cluster_leaders = [
    ["Control-plane", "Zenity", "Onyx close second; Island for zero-trust browser control"],
    ["SOC", "TENEX.AI", "Exaforce; Falcon IQ as platform upgrade; Elastic/Fortinet as incumbent alternatives"],
    ["IAM", "Oasis Security", "Auth0 AI (Okta) for IdP-native NHI; Cymphony for agent workforce governance"],
    ["Endpoint", "Glow / Ent.AI", "Bitdefender AI and Cylance AI as incumbent alternatives"],
    ["Offensive", "Irregular", "XBOW for continuous pentest; Bionic (CrowdStrike) for API appsec"],
    ["LLM appsec/runtime", "Oligo", "Lasso Security for CPU guardrails; TypeSafe AI for supply-chain"],
    ["Email/social-eng", "Adaptive Security", "Outtake; Frame Security for multi-channel defense"],
    ["GRC", "Alice", "OWASP ACS as standards anchor; Pulse Security for SecOps GRC"],
    ["DLP", "MIND Security", "Cyberhaven; Cryptee AI for GenAI DLP"],
    ["Enablers", "Cribl", "Cyabra for public-sector intel"],
    ["Cloud/infra", "Native Security", "Check Point CloudGuard AI; Ermetic AI (Tenable) for cloud EAM"],
    ["Services", "Accenture", "NopalCyber for AI-native MSSP"],
]

# Movements
new_names = [o["name"] for o in new_orgs]
tier_highlights = []
for o in new_orgs:
    tier = assign_tier(o["name"], o["hq"], o["size_tier"], o["stage"], o["cluster"], o["notes"])
    sig = assign_signal(o["name"], o["notes"], o["stage"], o["size_tier"])
    if tier in ("leader", "visionary"):
        tier_highlights.append(f"{o['name']} ({o['hq']}) → {tier}/{sig} — added {o['first_seen']}")

movements = {
    "newCount": new_count,
    "grewFrom": 248,
    "grewTo": total_count,
    "newClusters": [],
    "acquisition": "No verified acquisitions this cycle. Island launched as a new product/company (not an acquisition). Bionic was already part of CrowdStrike (acquired earlier).",
    "tierHighlights": tier_highlights[:8],
    "t3Flags": [
        "Spotlight Security (unknown HQ, T3 — minimal public info, marketing-only signal; added 2026-09-26)"
    ],
    "context": f"33 new active orgs added this cycle (2026-09-21 to 2026-09-27). Dominated by incumbent vendor AI launches (Elastic AI, Fortinet AI, Corelight AI, Gigamon AI, Check Point AI, Bitdefender AI, Cylance AI, Ermetic AI, Cribl AI, Comcast AI) and agent control-plane startups (AccuKnox, Allstar, Armis AI, Banyan, NanoCo, TypeSafe, Island). Frame Security and Cryptee AI add novel category entries in multi-channel social-engineering defense and GenAI DLP respectively."
}

# Geo summary with proper accounting of where the new HQs are
hq_counts = defaultdict(int)
for o in orgs:
    hq = o["hq"].strip()
    if "tel aviv" in hq.lower() or "israel" in hq.lower():
        hq_counts["Tel Aviv, Israel"] += 1
    elif "san francisco" in hq.lower() or "mountain view" in hq.lower() or "palo alto" in hq.lower() or "santa clara" in hq.lower() or "sunnyvale" in hq.lower() or "cupertino" in hq.lower() or "san jose" in hq.lower():
        hq_counts["Bay Area, CA, USA"] += 1
    elif "new york" in hq.lower():
        hq_counts["New York, NY, USA"] += 1
    elif "seattle" in hq.lower() or "redmond" in hq.lower() or "bellevue" in hq.lower():
        hq_counts["Seattle/Redmond, WA, USA"] += 1
    elif "austin" in hq.lower() or "dallas" in hq.lower():
        hq_counts["Texas, USA"] += 1
    elif "dublin" in hq.lower():
        hq_counts["Dublin, Ireland"] += 1
    elif "london" in hq.lower():
        hq_counts["London, UK"] += 1
    elif "paris" in hq.lower():
        hq_counts["Paris, France"] += 1
    elif "singapore" in hq.lower():
        hq_counts["Singapore"] += 1
    elif "bucharest" in hq.lower():
        hq_counts["Bucharest, Romania"] += 1
    elif "chicago" in hq.lower():
        hq_counts["Chicago, IL, USA"] += 1
    elif "miami" in hq.lower():
        hq_counts["Miami, FL, USA"] += 1
    elif "lyon" in hq.lower():
        hq_counts["Lyon, France"] += 1
    elif "columbia" in hq.lower():
        hq_counts["Columbia, MD, USA"] += 1
    elif "boston" in hq.lower() or "cambridge" in hq.lower():
        hq_counts["Boston/Cambridge, MA, USA"] += 1
    else:
        hq_counts[hq] += 1

geo_parts = sorted(hq_counts.items(), key=lambda x: -x[1])
geo_text = "Tel Aviv remains the densest single node (~" + str(hq_counts.get("Tel Aviv, Israel", 0)) + " orgs), with the Bay Area (~" + str(hq_counts.get("Bay Area, CA, USA", 0)) + ") and New York (~" + str(hq_counts.get("New York, NY, USA", 0)) + ") as the dominant US hubs. "
geo_text += f"This cycle added significant incumbent presence from {len([o for o in new_orgs if 'bucharest' in o['hq'].lower() or 'irvine' in o['hq'].lower() or 'philadelphia' in o['hq'].lower() or 'elkridge' in o['hq'].lower()])} new US-headquartered vendors (Comcast AI, Blackpoint Cyber, Bitdefender AI from Romania) — broadening geographic diversity beyond the startup hubs."

# Build full data structure
report_data = {
    "meta": {
        "title": "AI-Native Cyber Horizon — Weekly Quadrant",
        "date": "2026-09-27",
        "orgCount": total_count,
        "clusterCount": cluster_count,
        "newCount": new_count,
        "prevDate": "2026-09-20",
        "source": "~/ai-cyber-horizon/catalogue/catalogue.csv",
        "execSummary": exec_summary,
        "topRecommendations": top_recs,
        "clusterLeaders": cluster_leaders,
        "movements": movements,
        "geo": geo_text,
    },
    "clusters": [clusters_data[k] for k in sorted(CLUSTER_NAMES.keys()) if clusters_data[k]["count"] > 0]
}

# Write output
out_path = "/home/csimax/ai-cyber-horizon/reports/2026-09-27-quadrant-data.json"
with open(out_path, "w") as f:
    json.dump(report_data, f, indent=1, ensure_ascii=False)
print(f"Written: {out_path} ({len(json.dumps(report_data))} bytes)", file=sys.stderr)
print(f"  Clusters: {cluster_count}, Orgs: {total_count}, New: {new_count}", file=sys.stderr)
print(f"  First few orgs in cluster A:", file=sys.stderr)
for o in clusters_data["A"]["orgs"][:5]:
    print(f"    {o['name']} ({o['hq']}) [{o['tier']}] x={o['x']} y={o['y']}", file=sys.stderr)
sys.exit(0)