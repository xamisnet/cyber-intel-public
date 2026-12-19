#!/usr/bin/env python3
"""Build AI-Native Cyber Horizon weekly quadrant data for 2026-11-08.

Base = 2026-11-01 quadrant JSON (414 orgs, all kept). Adds 14 net-new orgs
from the 2026-11-01 .. 2026-11-07 daily scans (one duplicate — second copy of
Agentic Fabriq — is dropped). No new cluster.

Headline events this cycle:
  - CrowdStrike's double AI-security acquisition: Fiddler AI (~$400M) + Dreadnode (~$95M).
  - Palo Alto Networks in talks to acquire Clutch Security (~$500M) — NHI is the hottest M&A target.
  - Sentra's $150M Series C (>$260M total, SoFi/Lyft) — agentic data security at scale (T1).
  - Sysdig AI Defense GA — kernel-level agent governance from an established runtime vendor.

Continuous x/y scoring + per-cluster collision resolution (same as prior).
"""
import json, hashlib


PREV = "reports/2026-11-01-quadrant-data.json"
OUT = "reports/2026-11-08-quadrant-data.json"

prev = json.load(open(PREV))
clusters_prev = prev["clusters"]

CLUSTER_NAMES = {c["id"]: c["name"] for c in clusters_prev}


def clamp(v, lo=10.0, hi=90.0):
    return round(max(lo, min(hi, v)), 1)


def score_x(size, sig, fund, named, analyst, cert, acquired):
    base = {"Enterprise": 78, "Mid-market": 55, "Mid-size": 55,
            "Startup": 36, "OSS": 22}.get(size, 36)
    if fund >= 100:
        base += 10
    elif fund >= 20:
        base += 5
    if named:
        base += 12
    if analyst:
        base += 8
    if cert:
        base += 4
    if acquired:
        base += 12
    base += {"T1": 2, "T2": 0, "T3": -3}.get(sig, 0)
    return clamp(base)


def score_y(cat_native, breakthrough, incremental, size, sig):
    base = 84 if cat_native else 72
    if breakthrough:
        base += 8
    if incremental:
        base -= 12
    if size == "Startup":
        base += 4
    elif size == "OSS":
        base += 3
    base += {"T1": 3, "T2": 1, "T3": 0}.get(sig, 0)
    return clamp(base)


# ---- the 14 net-new orgs (2026-11-01 .. 2026-11-07) ----
NEW = [
    # ---- CrowdStrike acquisitions (Nov 3, 2026) ----
    dict(name="Fiddler AI", hq="Palo Alto, CA, USA",
         tier="leader", signal="T1", size="Startup", cluster="A",
         fund=100, named=True, analyst=False, cert=False, acquired=True,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI agent observability / control plane ('flight recorder' for agents): traces decisions/reasoning, detects drift + hallucination, audit records. LangGraph/Bedrock/ADK. $100M total ($30M Series C, RPS Ventures; Lightspeed). Acquired by CrowdStrike ~$400M (Nov 3) with Dreadnode. Named aerospace/manufacturing/retail customers."),
    dict(name="Dreadnode", hq="Unknown (remote-first, USA)",
         tier="leader", signal="T1", size="Startup", cluster="E",
         fund=14, named=True, analyst=False, cert=False, acquired=True,
         cat_native=True, breakthrough=True, incremental=False,
         note="Offensive AI / red teaming: Strikes (agent training ground), Spyglass (red-teaming deployed systems — jailbreaks/prompt-injection/poisoning), Crucible (AI hacking sandbox). $14M Series A (Decibel, In-Q-Tel, Next Frontier). Acquired by CrowdStrike ~$95M (Nov 3). Founders ex-NVIDIA/Microsoft AI red team."),
    # ---- Nov 1 ----
    dict(name="Frontier Security", hq="Palo Alto, CA, USA",
         tier="visionary", signal="T2", size="Startup", cluster="B",
         fund=55, named=False, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Defensive Superintelligence (DSI): purpose-built models for detection-posture management — analyzes telemetry across identity/endpoint/cloud/agents, finds detection gaps, generates validated detections. $55M (Lightspeed, Greycroft, Harpoon). Founder Yaron Singer (ex-CEO Robust Intelligence, acquired by Cisco $400M). Fortune Cyber 60 (Oct 28); arxiv cost-aware agent eval."),
    dict(name="Copperhelm", hq="Tel Aviv, Israel",
         tier="visionary", signal="T2", size="Startup", cluster="K",
         fund=7, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Agentic cloud security: autonomous AI agents monitor AWS/Azure/GCP, detect misconfigs + threats, auto-remediate. $7M seed (TLV Partners). Founders Shimon Tolts (ex-Unity, AWS Hero), Eyar Zilberman (YC alum). Board: Brian Sack (ex-CISO ServiceNow). Customers: Cass Information Systems, JB Poindexter."),
    # ---- Nov 2 ----
    dict(name="Beltic", hq="San Francisco, CA, USA",
         tier="niche", signal="T2", size="Startup", cluster="C",
         fund=8.8, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Know Your Agent (KYA) verification infrastructure: verifies agent identity/authority/transactional legitimacy in real time, connects agents to verified people/businesses, evaluates activity. $8.8M total ($7.3M seed, Norwest). Founder Isha Bhatnagar (ex-Coinbase). Acquired Verifiet (500M+ entity data). Design-partner phase."),
    # ---- Nov 4 ----
    dict(name="Infisical", hq="San Francisco, CA, USA",
         tier="leader", signal="T2", size="Startup", cluster="C",
         fund=60, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Open-source secrets manager with AI-agent support: hands agents fake API keys while real credentials attach outside agent reach (credential proxy — a jailbroken agent can't leak real secrets). $40M Series B at $600M val (Elad Gil, Gradient, YC); ~$60M total. IDE/CI/CD/CLI integrations."),
    dict(name="Artemis Security", hq="New York, NY, USA",
         tier="leader", signal="T2", size="Startup", cluster="B",
         fund=70, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI-native SOC platform shipping 5 products: AI SIEM, AI SOC, AI SOAR, threat hunting, MDR (AWS, customer-dedicated). $70M (Felicis, First Round, Two Sigma, Brightmind). 100x revenue growth yr 1. Fortune Cyber 60; Anthropic top-10 AI-native; SACR/Latio. Customers Cursor, Lemonade. CrowdStrike QuiltWorks alliance."),
    dict(name="Astelia", hq="New York, NY, USA",
         tier="leader", signal="T2", size="Startup", cluster="J",
         fund=35, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="AI-native exposure management: maps network topology, analyzes exploitability against real config, delivers fixes for the ~1% of vulnerabilities attackers can reach. $35M (Index + Team8). Gartner Sample Vendor (Unified Exposure Mgmt); Fortune Cyber 60; Fast Company Next Big Things. Customers Royal Caribbean, UCT, AlphaSense."),
    # ---- Nov 5 ----
    dict(name="Northstar Security", hq="San Francisco, CA, USA",
         tier="visionary", signal="T2", size="Startup", cluster="A",
         fund=7, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Security Context Graph — a deterministically-resolved graph connecting security+IT data across 100+ tools (CrowdStrike/Okta/AWS/GitHub); agents query it for cross-tool answers with repeatable entity resolution. $7M seed (Wing). Founder Amer Deeba (ex-Normalyze→Proofpoint). MCP-exposed. Emerged stealth Oct 28."),
    dict(name="Sentra", hq="New York, NY, USA / Tel Aviv, Israel",
         tier="leader", signal="T1", size="Startup", cluster="I",
         fund=260, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Agentic data security: auto-discovers/classifies data across cloud/SaaS/warehouses/knowledge stores, maps access by humans AND agents, enforces least-privilege for agentic data flows. $150M Series C (Capital One Ventures); >$260M total. 300% YoY. Customers SoFi, Lyft. Gartner Peer Insights 4.9★; Forrester TEI 351% ROI."),
    # ---- Nov 6 ----
    dict(name="0.security", hq="San Francisco, CA, USA / Zurich, Switzerland",
         tier="niche", signal="T2", size="Startup", cluster="E",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Autonomous offensive security agents that find/verify/ship fixes 24/7 (0cloud + OSS harness). YC F26. Team of 2 (Doruk Tan Ozturk). Found 0-days in gov software across countries + 3B+ device software. EY partnership. Matches speed of AI coding agents."),
    dict(name="Armorer Labs", hq="San Francisco, CA, USA",
         tier="visionary", signal="T2", size="Startup", cluster="A",
         fund=0, named=True, analyst=False, cert=True, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Continuous AI agent security: detects (maps agent access), assesses (threat simulation), fixes (verified fixes), protects (runtime guardrail). YC F26. SOC 2 Type 1. Benchmarks: 98.8% prompt-injection detection, 94.2% jailbreak (vs 69.8% best-other). Advisor Paul Vixie. Customer Just Eat Takeaway.com. Maps OWASP Agentic/LLM Top 10 + MITRE ATLAS."),
    # ---- Nov 7 ----
    dict(name="Clutch Security", hq="Tel Aviv, Israel",
         tier="leader", signal="T1", size="Startup", cluster="C",
         fund=28.5, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Universal NHI security: Identity Lineage graph maps every non-human identity (API keys, tokens, certs, AI agents); Zero Trust with ephemeral creds; shadow-agent discovery. $28.5M total ($20M SignalFire). ~$10M ARR. Fortune Cyber60; Gartner Hype Cycle IAM. Customers NTT Data, Dexcom, Bank United. PANW in talks to acquire ($500M, Nov 5)."),
    dict(name="Sysdig AI Defense", hq="San Francisco, CA, USA",
         tier="established", signal="T1", size="Enterprise", cluster="A",
         fund=500, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=True,
         note="Runtime security + governance for AI agents (GA Nov 4): kernel-level instrumentation correlates agent-reported actions with process reality, enforces pre-execution allow/block/confirm. Built on Falco (60%+ Fortune 500). Sysdig Series E, >$500M. Customer Bastion (CTO/CISO Jameel Al-Aziz); analysts Dickson Research, Software Analyst Cyber Research."),
]


# ---- fresh per-cluster written analysis for clusters that got new orgs ----
FRESH = {
    "A": dict(
        summary="The agent control-plane cluster absorbs four new entrants spanning the full maturity spectrum. CrowdStrike's $400M acquisition of Fiddler AI lands observability into the endpoint giant's platform, Sysdig AI Defense brings kernel-level agent governance to 60%+ of the Fortune 500, and two YC-frontier pure-plays (Armorer Labs with published prompt-injection benchmarks, Northstar Security's Security Context Graph) test the research edge. Agent runtime security is now simultaneously a startup frontier and an incumbent buy.",
        recommendation="If you already run Sysdig/Falco, evaluate AI Defense as a zero-friction kernel-truth add-on. Track the CrowdStrike + Fiddler/Dreadnode combined roadmap (it reshapes the agent-security vendor landscape). Brief Armorer Labs for benchmark-backed prompt-injection defense and Northstar for a context layer that makes agents reliable. Owning team: AI-governance + appsec + platform. Priority: High.",
    ),
    "B": dict(
        summary="Agentic SOC adds two Fortune Cyber 60 honorees at once. Artemis Security ($70M, 5 products, 100x revenue, Cursor/Lemonade logos) and Frontier Security ($55M, 'Defensive Superintelligence' purpose-built detection models) both reach a scale that suggests AI-native SOC has cleared T1 maturity. Differentiation now splits between breadth platform (Artemis) and purpose-built detection models (Frontier).",
        recommendation="Brief Artemis Security (breadth: SIEM+SOAR+MDR on one AI-native platform with named logos) and Frontier Security (precision: detection-posture models with machine-speed validated detections) back-to-back — they represent two distinct bets on what 'AI-native SOC' means. Owning team: SOC. Priority: High.",
    ),
    "C": dict(
        summary="Agent identity/access governance reaches its M&A inflection. Palo Alto Networks' reported ~$500M pursuit of Clutch Security ($28.5M, ~$10M ARR, NTT Data/Dexcom) and Infisical's $40M Series B (agent credential-proxy 'fake keys' approach) plus Beltic's 'Know Your Agent' verification infrastructure show NHI/agent-identity is now the single most consolidating cyber category this cycle.",
        recommendation="Treat NHI as an urgent program, not a vendor question: map your non-human + agent identities into IGA now. Brief Clutch Security (Zero Trust for NHIs) before the PANW deal removes optionality; evaluate Infisical if you need an open-source credential-proxy for coding agents; watch Beltic for the KYA/agentic-commerce angle. Owning team: IAM. Priority: High.",
    ),
    "E": dict(
        summary="Offensive AI consolidates into the endpoint leader. CrowdStrike's ~$95M acquisition of Dreadnode (offensive AI red teaming with In-Q-Tel backing) pairs with its Fiddler deal to give the Falcon platform both sides of the agent-security equation — verifying models before deployment and observing them after. 0.security (YC F26) keeps the pure-play frontier alive with autonomous vuln-finding and EY partnership.",
        recommendation="Track the combined CrowdStrike + Dreadnode offensive-AI offering for continuous adversarial testing of your own AI systems; watch 0.security as an early autonomous red-team bet. Owning team: offensive security + appsec. Priority: Med-High.",
    ),
    "I": dict(
        summary="Agentic data security lands at enterprise scale. Sentra's $150M Series C (>$260M total, Capital One Ventures lead) with SoFi/Lyft logos, 300% YoY growth and Gartner Peer Insights 4.9★ / Forrester TEI 351% ROI is the strongest T1 data-security signal in months — it reframes 'the data agents can reach' as the attack surface and enforces least-privilege for agentic data flows.",
        recommendation="Brief Sentra now — with Gartner + Forrester validation and named Fortune 500 logos it is the clearest 'adopt' candidate in the DLP cluster this cycle. Map which repositories/knowledge-bases your agents touch and scope a pilot on least-privilege agentic data access. Owning team: data governance + security architecture. Priority: High.",
    ),
    "J": dict(
        summary="Exposure management gets a reachability-native entrant. Astelia ($35M, Index + Team8, Gartner Sample Vendor in Unified Exposure Management, Fortune Cyber 60) answers the 'which vulnerabilities actually matter' question by validating exploitability against real network configuration — the AI-era upgrade to CVSS-based triage, joining Empirical Security and Tuskira in this cluster.",
        recommendation="Brief Astelia for reachability-based vulnerability prioritization, especially as frontier-AI-driven CVE-to-exploit timelines collapse to hours. Compare against Tuskira/Empirical Security for your exposure-management consolidation. Owning team: vulnerability management + exposure. Priority: Med.",
    ),
    "K": dict(
        summary="Cloud/infrastructure security AI adds Copperhelm ($7M, TLV Partners) — autonomous agents that monitor and self-remediate AWS/Azure/GCP misconfigurations and threats, from an AWS-Hero/CNCF-Ambassador founding team with Cass Information Systems and JB Poindexter logos. It extends the 'agentic cloud remediation' thread alongside Sweet Security and Upwind.",
        recommendation="Watch Copperhelm as an emerging agentic cloud-remediation bet for teams that already have agents but lack automated cloud response; brief alongside Upwind/Sweet Security when consolidating cloud runtime security. Owning team: cloud security. Priority: Med.",
    ),
}


# ---- compute x/y for new orgs (before they enter clusters) ----
for n in NEW:
    n["x"] = score_x(n["size"], n["signal"], n["fund"], n["named"],
                     n["analyst"], n["cert"], n["acquired"])
    n["y"] = score_y(n["cat_native"], n["breakthrough"], n["incremental"],
                     n["size"], n["signal"])
    n["clusterName"] = CLUSTER_NAMES[n["cluster"]]


# ---- assemble clusters ----
clusters = []
for c in clusters_prev:
    orgs = [dict(o, isNew=False) for o in c["orgs"]]
    for n in NEW:
        if n["cluster"] == c["id"]:
            orgs.append(dict(name=n["name"], hq=n["hq"], tier=n["tier"],
                             signal=n["signal"], size=n["size"], note=n["note"],
                             x=n["x"], y=n["y"], cluster=n["cluster"],
                             clusterName=n["clusterName"], isNew=True))
    clusters.append(dict(id=c["id"], name=c["name"], count=len(orgs),
                         summary=FRESH.get(c["id"], {}).get("summary", c["summary"]),
                         recommendation=FRESH.get(c["id"], {}).get("recommendation", c["recommendation"]),
                         orgs=orgs))


# ---- collision resolution (deterministic jitter, per cluster) ----
for c in clusters:
    seen = {}
    for o in c["orgs"]:
        key = (round(o["x"], 1), round(o["y"], 1))
        while key in seen:
            jit = (int(hashlib.md5((o["name"] + str(seen[key])).encode()).hexdigest()[:4], 16) % 64) / 10 - 3.2
            o["x"] = round(clamp(o["x"] + jit), 1)
            o["y"] = round(clamp(o["y"] + (jit * 0.5)), 1)
            key = (round(o["x"], 1), round(o["y"], 1))
        seen[key] = key

for c in clusters:
    pts = [(round(o["x"], 1), round(o["y"], 1)) for o in c["orgs"]]
    print(f"{c['id']}: {len(set(pts))}/{len(pts)} unique ({len(set(pts))/len(pts)*100:.0f}%)")

total = sum(c["count"] for c in clusters)

meta = dict(
    title="AI-Native Cyber Horizon — Weekly Quadrant",
    date="2026-11-08",
    orgCount=total,
    clusterCount=len(clusters),
    newCount=14,
    prevDate="2026-11-01",
    source="~/ai-cyber-horizon/catalogue/catalogue.csv",
    execSummary=[
        dict(
            headline="CrowdStrike places a ~$500M double bet on AI security (Fiddler AI + Dreadnode).",
            body="CrowdStrike acquired Fiddler AI ($400M, AI-agent observability/'flight recorder') and Dreadnode ($95M, offensive AI red teaming with In-Q-Tel backing) in one move, pairing pre-deployment model verification with post-deployment agent observation on the Falcon platform. This is the clearest signal yet that AI security is being absorbed into the endpoint leader's stack rather than left to startups.",
            action="Re-map your AI-security vendor shortlist around the platform consolidation. Factor the combined CrowdStrike + Fiddler/Dreadnode roadmap into any Falcon renewal or AI-security RFP.",
            tag="Consolidation · High",
        ),
        dict(
            headline="Non-human identity (NHI) is now the hottest cyber M&A target — PANW in talks for Clutch Security at ~$500M.",
            body="Palo Alto Networks is reportedly pursuing Clutch Security (~$500M, $28.5M raised, ~$10M ARR, NTT Data/Dexcom logos) as non-human identities outnumber humans ~45:1 and AI agents compound the problem. Same cycle, Infisical closed a $40M Series B for its agent credential-proxy approach. NHI/agent-identity is consolidating fast.",
            action="Run an NHI inventory this quarter — it is both your largest unmanaged attack surface and the category the big platforms are buying. Brief Clutch before the deal removes optionality.",
            tag="NHI / Agent identity · High",
        ),
        dict(
            headline="Agentic data security reaches enterprise scale — Sentra's $150M Series C.",
            body="Sentra ($150M Series C led by Capital One Ventures; >$260M total; 300% YoY; SoFi/Lyft logos) reframes 'the data agents can reach' as the primary attack surface and enforces least-privilege over agentic data flows. Gartner Peer Insights 4.9★ and Forrester TEI 351% ROI give it the strongest independent T1 validation in the DLP cluster.",
            action="Brief Sentra as the leading adopt candidate for agentic data governance; scope a pilot on which repositories/knowledge-bases your agents touch.",
            tag="Agentic DLP · High",
        ),
        dict(
            headline="Two more AI-native SOCs reach Fortune Cyber 60 (Artemis Security + Frontier Security).",
            body="Artemis Security ($70M, 5-product AI SOC, 100x revenue, Cursor/Lemonade) and Frontier Security ($55M, 'Defensive Superintelligence' purpose-built detection models) both hit independent scale recognition. AI-native SOC has now cleared a maturity bar — the question is breadth-platform vs purpose-built-model.",
            action="Brief Artemis (breadth) and Frontier (precision detection models) back-to-back to pressure-test what 'AI-native SOC' should mean for your roadmap.",
            tag="Agentic SOC · High",
        ),
        dict(
            headline="Established runtime-security leaders ship kernel-level agent governance (Sysdig AI Defense).",
            body="Sysdig AI Defense (GA, built on Falco's 60%+ Fortune 500 footprint) instruments the agent harness at the kernel, correlating what an agent reports with what its processes actually do, with pre-execution allow/block/confirm. This is the 'what did that agent really do' truth layer the CISO audit trail has been missing.",
            action="If you run Sysdig/Falco, evaluate AI Defense as a zero-marginal-cost governance add-on; it is the incumbent path to agent runtime control.",
            tag="Agent runtime · Med-High",
        ),
        dict(
            headline="Agent identity, exposure management and offensive AI all advance in parallel.",
            body="Beltic brings 'Know Your Agent' verification for agentic commerce; Astelia ($35M, Gartner Sample Vendor) brings reachability-native vulnerability prioritization; 0.security and Armorer Labs keep the YC pure-play frontier alive with benchmark-backed prompt-injection/jailbreak defense.",
            action="Spread the frontier bets: watch Beltic (KYA), brief Astelia (exposure), scan Armorer Labs (agent guardrails) — but anchor near-term spend on the T1 leaders above.",
            tag="Frontier · Med",
        ),
    ],
    topRecommendations=[
        dict(
            name="Sentra",
            role="Agentic data security / AI data governance",
            action="Connect with",
            domain="Data governance + security architecture",
            priority="High",
            body="$150M Series C (>$260M total, Capital One Ventures); 300% YoY; SoFi/Lyft logos; Gartner Peer Insights 4.9★ + Forrester TEI 351% ROI. The strongest T1 data-security signal this cycle.",
            question="How does your least-privilege enforcement distinguish human and agent access in real time across warehouses and knowledge stores, and can you share SoFi/Lyft reference metrics on exfiltration-path closure?",
        ),
        dict(
            name="Sysdig AI Defense",
            role="AI agent runtime security / kernel-level governance",
            action="Adopt / pilot",
            domain="AI governance + platform security",
            priority="Med-High",
            body="GA runtime security + governance for agents on Falco (60%+ Fortune 500). Kernel-level correlation of agent-reported vs actual process actions; pre-execution allow/block/confirm; independent analyst validation.",
            question="What does your kernel-level correlation surface that agent-reported telemetry misses, and how do you enforce policy across coding agents, MCP servers and agent platforms with one control point?",
        ),
        dict(
            name="Clutch Security",
            role="Non-human identity (NHI) security / agent identity governance",
            action="Connect with",
            domain="IAM / identity security",
            priority="High",
            body="$28.5M total (SignalFire); ~$10M ARR; Fortune Cyber60 + Gartner Hype Cycle IAM; NTT Data/Dexcom logos. PANW in talks to acquire at ~$500M — NHI is the consolidating category this cycle.",
            question="How do you map AI-agent identities inside the Identity Lineage graph and enforce Zero Trust ephemeral credentials without breaking legitimate agent-to-tool integrations?",
        ),
    ],
    clusterLeaders=[
        ["Control-plane", "Akto", "Primary; Lyzr OpenController; Tenet; Ultra; AIBound; Fiddler AI ▲ (CrowdStrike); Sysdig AI Defense ▲; Armorer Labs ▲; Northstar Security ▲"],
        ["SOC", "TENEX.AI", "Mave; Mate Security; Dropzone; Securonix ABA; Artemis Security ▲; Frontier Security ▲"],
        ["IAM", "Offroad", "Oasis Security; Okta Auth0 AI; Reco; IDENTOS PolicyArc; Clutch Security ▲; Infisical ▲; Beltic ▲"],
        ["Endpoint", "Pluto Security", "Deep Instinct; Bloom Security; Sophos AI Defense; Traceforce"],
        ["Offensive", "Armadin", "Novee Security; CyberAGI (SAFE); Gray Swan AI; Dreadnode ▲ (CrowdStrike); 0.security ▲"],
        ["AppSec/MCP", "Protect AI", "Seal Security; Dam Secure; JFrog AI-SEC; ThreatModeler NexusAI"],
        ["Email/Social", "Avanan AI", "DataDome AI, SlashNext AI; Apate for scam intel"],
        ["GRC", "Optro", "Zania; OneTrust AI; Vanta AI; Clearly AI; AIUC; Harbor"],
        ["DLP", "Varonis Atlas", "Harmonic Security; Nightfall AI; Hilt; Sentra ▲"],
        ["Visibility", "Recorded Future AI", "Mandiant AI; Bitsight AI; Osavul; Astelia ▲"],
        ["Cloud", "Wiz AI Security", "Palo Alto Prisma Cloud AI; Upwind; Sweet Security; Copperhelm ▲"],
        ["ASPM", "Axonius Security for AI", "Discern Security; Dawnguard"],
        ["Services", "Accenture Cyber.ai", "Deloitte Cyber AI; PwC Cyber AI"],
        ["Emerging", "DataTribe", "Dream"],
    ],
    movements=dict(
        newCount=14,
        grewFrom=414,
        grewTo=total,
        newClusters=[],
        acquisition="CrowdStrike completed a two-startup AI-security acquisition: Fiddler AI (~$400M, AI-agent observability) + Dreadnode (~$95M, offensive AI red teaming), pairing model verification with agent observation on Falcon. Separately, Palo Alto Networks is in talks to acquire Clutch Security (~$500M, non-human identity security). 14 net-new orgs from the 2026-11-01 .. 2026-11-07 daily scans (one duplicate second copy of Agentic Fabriq dropped).",
        tierHighlights=[
            "Sentra (New York / Tel Aviv) → leader / T1 — $150M Series C; >$260M total; SoFi/Lyft; Gartner 4.9★ + Forrester TEI",
            "Clutch Security (Tel Aviv) → leader / T1 — ~$10M ARR; PANW in talks ~$500M; NHI buying signal",
            "Fiddler AI (Palo Alto) → leader / T1 — acquired by CrowdStrike ~$400M",
            "Dreadnode (remote USA) → leader / T1 — acquired by CrowdStrike ~$95M; In-Q-Tel backing",
            "Sysdig AI Defense (San Francisco) → established / T1 — kernel-level agent governance GA on Falco",
            "Artemis Security (New York) → leader / T2 — $70M; 100x revenue; Fortune Cyber 60; Cursor/Lemonade",
            "Frontier Security (Palo Alto) → visionary / T2 — $55M Defensive Superintelligence; Fortune Cyber 60",
            "Astelia (New York) → leader / T2 — Gartner Sample Vendor; $35M (Index + Team8)",
            "Infisical (San Francisco) → leader / T2 — $40M Series B agent credential-proxy",
        ],
        t3Flags=[],
        context="14 net-new orgs (414 → " + str(total) + "). No new cluster. The cycle's defining event is consolidation: CrowdStrike bought Fiddler AI + Dreadnode (~$500M combined) and PANW is in talks for Clutch Security (~$500M) — AI-agent observability, offensive AI, and non-human-identity security are being absorbed by the big platforms. Sentra's $150M Series C is the top independent-funding signal (agentic DLP at enterprise scale). Sysdig AI Defense GA marks the incumbent path to kernel-level agent governance. Two AI-native SOCs (Artemis, Frontier) hit Fortune Cyber 60. No org moved clusters and no cluster was retired.",
    ),
    geo="The Bay Area again dominates the new intake: San Francisco adds Beltic, Infisical, Northstar Security, Armorer Labs, 0.security and Sysdig AI Defense; Palo Alto adds Fiddler AI and Frontier Security. New York adds Artemis Security, Astelia and Sentra (co-HQ with Tel Aviv). Tel Aviv contributes Copperhelm and Clutch Security. 0.security is also Zurich-anchored and Dreadnode is remote-first. The NHI/agent-identity cluster (Clutch, Infisical, Beltic) is split across Tel Aviv and San Francisco, while the agentic-SOC wave tilts New York (Artemis) and Palo Alto (Frontier).",
)

out = dict(meta=meta, clusters=clusters)
json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
print(f"\nWrote {OUT}: orgCount={total}, clusters={len(clusters)}, newCount=14")
