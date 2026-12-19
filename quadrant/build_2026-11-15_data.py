#!/usr/bin/env python3
"""Build AI-Native Cyber Horizon weekly quadrant data for 2026-11-15.

Base = 2026-11-08 quadrant JSON (428 orgs, all kept). Adds 11 net-new orgs
from the 2026-11-11 .. 2026-11-14 daily scans. Two of the 13 raw ACH rows
(White Circle, JetStream Security) are duplicates of orgs already tracked in
cluster A / H and are dropped. AIR Security (air.security, Yair Saban, Sequoia/
Greenoaks) is distinct from a prior "AIR Security" (Itamar Alkalai, ex-Cato)
entry and is added disambiguated as "AIR Security (air.security)".

Headline events this cycle:
  - AI-native DFIR crystallizes as a new sub-category: Asymmetric Security + Cydelphi.
  - Daylight Security $80M Series B (Goldman Sachs) — AI-native MDR at scale (T1).
  - Agent control-plane stays the deep-funding frontier: Bay ($37M Battery/Microsoft),
    WhiteMatter ($20M Blumberg), AIR Security ($50M Sequoia/Greenoaks).
  - Incumbent PAM lands agent governance: BeyondTrust AI Agent Security GA.
  - Cisco open-sources session-level agent-attack detection (Project Quarry).

Continuous x/y scoring + per-cluster collision resolution (same as prior).
"""
import json, hashlib

PREV = "reports/2026-11-08-quadrant-data.json"
OUT = "reports/2026-11-15-quadrant-data.json"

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


# ---- the 11 net-new orgs (2026-11-11 .. 2026-11-14) ----
NEW = [
    # ---- Cluster A: Agent Control-Plane / Agent Security Platform ----
    dict(name="Bay", hq="Tel Aviv, Israel",
         tier="leader", signal="T1", size="Startup", cluster="A",
         fund=50, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI agent security platform: agent discovery, contextual intelligence, adaptive guardrails and real-time enforcement at the execution layer — no persistent endpoint agent, kernel driver or network proxy. Covers employee devices, cloud infra, SaaS. $50M total ($37M Series A Battery Ventures + $13M seed YL Ventures/Striker; Micron Ventures, M12/Microsoft, Assaf Rappaport/Wiz CEO as angel). Founders Yuval Zacharia (ex-Unit 8200/ex-Hunters), Aner Morag (ex-Noname), Boris Danilovich (ex-CrowdStrike/Preempt). Customers Micron (150K endpoints), Peloton, ClickUp, Wix."),
    dict(name="Cisco Project Quarry", hq="San Jose, CA, USA",
         tier="visionary", signal="T2", size="OSS", cluster="A",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Open source by the Cisco AI Defense team (Adam Swanda, Ravikumar Balakrishnan, Amy Chang, Konstantin Berlin) — a NeuroSymbolic rule language (Quarry) for detecting multi-step AI-agent attacks across sessions (not single prompts/actions). Combines ML classifiers + exact rule checks; covers LLM conversations, tool calls, MCP interactions, multimodal. Ships a rule starter pack + Claude Code/Codex plugins; integrates Cisco DefenseClaw + Splunk. Demonstrates the gap via a real Hugging Face incident case study."),
    dict(name="BeyondTrust AI Agent Security", hq="Atlanta, GA, USA",
         tier="established", signal="T2", size="Enterprise", cluster="A",
         fund=0, named=False, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=True,
         note="New product line (GA Nov 4, 2026 for Windows/macOS) on the Pathfinder platform from BeyondTrust (~$600M+ ARR, est. 1985, Gartner MQ leader in PAM). Distinguishes AI-agent actions from human-user actions at runtime and applies policy before each agent executes. Visibility (discover agents across endpoints) + intelligence (human-vs-agent) + protection (JIT approval/review). Co-developed with Phantom Labs (whose research found ~1.28M shell commands from ~132K prompts, 85% of coding-agent users had >=1 MCP server)."),
    dict(name="WhiteMatter", hq="San Francisco, CA / Austin, TX, USA",
         tier="leader", signal="T1", size="Startup", cluster="A",
         fund=24, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Guardian Agent architecture: deploys one dedicated guardian agent per AI agent running in the environment, scaling autonomously as agents multiply. Single-gateway deployment for visibility (discovery across endpoint/cloud/SaaS/code), governance, security (observe+secure each action) and optimization. Self-hosted model/GPUs (no customer tokens). 2.25M agents under management, 116B AI interactions. $24M total ($20M Series A Blumberg Capital + Crew Capital/Sprout & Oak). CEO Vidit Arora (ex-VMware). Customers Vodafone, Sentara Healthcare, Concentrix, UiPath, Saviynt."),
    dict(name="AIR Security (air.security)", hq="New York, NY, USA",
         tier="visionary", signal="T2", size="Startup", cluster="A",
         fund=50, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="AI firewall for the agent supply chain: discovers and evaluates every skill, plugin, MCP server and add-on across an enterprise's AI-agent supply chain, before and after deployment. Screens external instruction sources, hidden behaviors, typo-squatted packages. Original research: found 17,800+ public AI add-ons (6.7M installs) using untrusted external instructions; AI 'skills' impersonating Anthropic/OpenAI to bypass security reviews. $50M seed (Sequoia Capital + Greenoaks; Swish Ventures/Netz; angels Zach Frankel/Cognition, Yinon Costica/Wiz). Founder Yair Saban (ex-Unit 8200); CSO Ryan Knisley (ex-CISO Disney, Costco). Fortune Cyber 60. Distinct from prior 'AIR Security' entry."),
    # ---- Cluster B: AI-Native SOC / Agentic SecOps ----
    dict(name="Daylight Security", hq="Tel Aviv, Israel",
         tier="leader", signal="T1", size="Startup", cluster="B",
         fund=120, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI-native MDR / managed SOC: Aura platform has AI agents handle routine detection/investigation/response while human engineers build/tune agents and take judgment calls. Claims detect in seconds, contain in minutes (up to 10x faster than human-staffed MDR); 40x revenue growth in past year. $120M total ($80M Series B led by Goldman Sachs Alternatives Growth Equity; Okta Ventures strategic, Bain Capital Ventures, Craft). Valuation ~$400M, 80 employees. Customers Miro, Lovable, LastPass, Rogo, dLocal. Also monitors customer AI systems for prompt injection/MCP risks."),
    dict(name="Asymmetric Security", hq="San Francisco, CA / London, UK",
         tier="visionary", signal="T2", size="Startup", cluster="B",
         fund=4.2, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="First full-stack AI-native Digital Forensics & Incident Response: AI agents autonomously conduct end-to-end deep forensic investigations (not just assisting human analysts). Already responded to hundreds of cyberattacks; working with the world's largest global insurers. $4.2M oversubscribed pre-seed (Susa Ventures; Halcyon, Overlook). Founders Alexis Carlier (GovAI), Zainab Ali Majid, Pippa Thompson (Oxford/Stanford/RAND/Palo Alto/CrowdStrike)."),
    dict(name="Cydelphi", hq="Dallas, TX, USA",
         tier="visionary", signal="T2", size="Startup", cluster="B",
         fund=3, named=False, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="CYVISIONARY — AI-native DFIR covering the full lifecycle: continuous preparation (baselines, air-gapped recovery artifacts), AI triage (agentic AI maps TTPs/IOCs in minutes), automated containment/eradication, and verified recovery. Claims 75% faster recovery, up to 84% cost reduction, 5x team efficiency; validated by Forrester analyst Jess Burn. $3M seed (Glasswing Ventures; Blu Ventures). Founders Ron Newman (ex-SVP Cyderes), Lee Patenaude (ex-NTT Security), Doron Kolton (ex-TopSpin founder)."),
    # ---- Cluster E: AI Offensive / Continuous Pentest & AppSec ----
    dict(name="Finite State", hq="Columbus, OH, USA",
         tier="leader", signal="T2", size="Mid-market", cluster="E",
         fund=27, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI-powered product-security OS for connected devices: analyzes compiled firmware (130+ binary formats) to reveal hidden components, detect known/zero-day vulnerabilities, prove exploitability via AI agents, and auto-generate regulatory compliance reports (EU CRA, FDA, FCC). $27M Series C (The O.H.I.O. Fund; CIBC, Energy Impact Partners, Energize, National Grid). Founded 2016 (Matt Wyckhouse); Inc. 5000 2026. Customers Johnson Controls, Google, Aptiv, Hitachi Energy, Quectel, Hubbell."),
    dict(name="Lazarus AI", hq="Boston, MA, USA",
         tier="niche", signal="T3", size="Startup", cluster="E",
         fund=43, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Enterprise AI platform with Clearwing cyber product: autonomous vulnerability scanner + source-code hunter (inspired by Anthropic's Glasswing). Finds vulns in source, reproduces them, grades evidence, proposes fixes — engineers decide when to land. Open source (GitHub Lazarus-AI/clearwing). $43M from QBE, State Farm Ventures + others. Signal note: primary source is a Business Wire press release (treat cautiously); some independent AI-TechPark/HPCwire/Beinsure coverage + OSS."),
    # ---- Cluster F: LLM/GenAI AppSec, MCP & AI Runtime Security ----
    dict(name="Arcjet", hq="San Francisco, CA / London, UK",
         tier="visionary", signal="T2", size="Startup", cluster="F",
         fund=12, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="In-code runtime security for AI apps and coding agents: custom-trained local AI security models (Himalia, Thebe, Carme) run in the user's environment for rate limiting, bot detection and API-abuse prevention. Nov 2026 added AI security models for coding agents (Claude Code, Codex, Cursor, Muse Code, Copilot) + MCP security and agent policy enforcement. ~$12M total ($8.3M Series A Plural + a16z/Seedcamp + $3.6M seed a16z). Founder David Mytton (ex-Server Density). 1,000+ devs, 500+ production apps."),
]

# ---- fresh per-cluster written analysis for clusters that got new orgs ----
FRESH = {
    "A": dict(
        summary="The agent control-plane cluster adds five entrants spanning the full maturity spectrum and confirms it is simultaneously the deepest-funded startup frontier and a target for incumbent product lines. Bay ($50M, Battery/Microsoft/YL, Micron/Peloton/ClickUp/Wix logos) does execution-layer enforcement with no agent/kernel/proxy footprint; WhiteMatter ($24M, Blumberg, Vodafone/Sentara/UiPath) scales a 'guardian agent per agent' architecture; AIR Security ($50M Sequoia/Greenoaks, Fortune Cyber 60) screens the agent supply-chain and published research on 17,800+ risky AI add-ons; Cisco open-sources session-level agent-attack detection (Project Quarry); and BeyondTrust (a Gartner MQ PAM leader) ships AI Agent Security as a GA product line. The category now has named Fortune 100 logos, original research, and incumbent validation in a single cycle.",
        recommendation="This is the shortlist to build now, before consolidation. Brief Bay (execution-layer enforcement, T1, Fortune 1000 logos) and WhiteMatter (guardian-agent governance, T1, 2.25M agents under management) back-to-back. Watch Cisco Project Quarry as a zero-cost OSS detection starter-pack, and AIR Security for the agent supply-chain angle. If you already run BeyondTrust, evaluate AI Agent Security as a low-friction PAM extension. Owning team: AI governance + appsec + platform. Priority: High.",
    ),
    "B": dict(
        summary="Agentic SecOps adds the strongest AI-native MDR signal yet and the first two AI-native DFIR startups. Daylight Security ($120M total, $80M Series B led by Goldman Sachs Alternatives with Okta Ventures, WSJ coverage, 40x revenue, Miro/Lovable/LastPass/Rogo logos) is the take-the-meeting leader. Asymmetric Security ($4.2M Susa) and Cydelphi ($3M Glasswing, validated by Forrester's Jess Burn) arrive simultaneously to define AI-native DFIR — agents that run deep forensic investigations end-to-end and cut recovery from days to hours.",
        recommendation="Brief Daylight Security this cycle (AI-native MDR at scale from a Goldman-Sachs-backed team) — it is the clearest SOC 'connect with' in weeks. Track Asymmetric Security + Cydelphi as an emerging DFIR pair to pilot for IR-capacity gaps; their simultaneous arrival signals a genuine new sub-category rather than a one-off. Owning team: SOC + incident response. Priority: High.",
    ),
    "E": dict(
        summary="The offensive/AppSec cluster gains two product-security entrants on the device and source-code side. Finite State ($27M Series C, Johnson Controls/Google/Aptiv/Hitachi Energy logos) applies AI to compiled-firmware analysis with auto-generated EU CRA/FDA/FCC compliance — sharply timed to the incoming Cyber Resilience Act. Lazarus AI ($43M QBE/State Farm; Clearwing) brings an autonomous open-source vulnerability scanner that reproduces and grades findings (a PR-led signal, flag for verification).",
        recommendation="Brief Finite State if you ship connected/embedded devices or medical/food equipment — automated CRA/FDA/FCC compliance reporting is a live regulatory risk, and their named-logo traction is the proof point to interrogate. Watch Clearwing (open source) as an autonomous SAST/vuln-hunting bet, but treat its funding claims with the usual press-release caution. Owning team: AppSec + product security. Priority: Med.",
    ),
    "F": dict(
        summary="LLM/GenAI AppSec and runtime security adds Arcjet ($12M total, a16z/Plural) — custom-trained local AI security models embedded in-code for agent/app runtime protection (rate limiting, bot detection, prompt-injection and API-abuse defense, plus MCP policy). 1,000+ developers and 500+ production apps give it early developer-community traction.",
        recommendation="Watch Arcjet as a developer-first in-code security bet; it competes on embedding protection at the code layer rather than as a network proxy, which matters for latency-sensitive agent workloads. Brief when you have a coding-agent fleet you want to protect without a proxy hop. Owning team: AppSec + platform engineering. Priority: Med-Low.",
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
    date="2026-11-15",
    orgCount=total,
    clusterCount=len(clusters),
    newCount=11,
    prevDate="2026-11-08",
    source="~/ai-cyber-horizon/catalogue/catalogue.csv",
    execSummary=[
        dict(
            headline="Daylight Security lands an $80M Series B led by Goldman Sachs — the strongest AI-native MDR signal yet.",
            body="Daylight Security (Tel Aviv) raised $80M (Growth Equity at Goldman Sachs Alternatives, with Okta Ventures strategic; ~$400M valuation, 40x YoY revenue) for its Aura agentic MDR platform. Named customers Miro, Lovable, LastPass, Rogo and dLocal; it also monitors customer AI systems for prompt injection and MCP risk. AI-native managed SOC has now cleared a clear enterprise-funding bar.",
            action="Book Daylight for your SOC roadmap — AI-native MDR that claims 10x faster detection/containment and has both Goldman-Sachs capital and named logos behind it.",
            tag="Agentic SOC · High",
        ),
        dict(
            headline="AI-native DFIR crystallizes as a new sub-category — two startups land simultaneously.",
            body="Asymmetric Security ($4.2M Susa, SF/London) and Cydelphi ($3M Glasswing, Dallas, Forrester-validated) both launched AI-native Digital Forensics & Incident Response this cycle: agents that autonomously run end-to-end forensic investigations and cut recovery from days to hours. Their simultaneous arrival signals a genuine new market rather than a one-off.",
            action="Track the DFIR pair as an IR-capacity pilot candidate — automating deep forensics is the highest-leverage fix for the SOC/IR staff shortage.",
            tag="AI-native DFIR · Med-High",
        ),
        dict(
            headline="Agent control-plane stays the deep-funding frontier with $127M across three startups + an incumbent GA.",
            body="Bay ($37M Series A Battery/Microsoft/Micron, Fortune-1000 logos), WhiteMatter ($20M Series A Blumberg, 2.25M agents under management, Vodafone/UiPath) and AIR Security ($50M seed Sequoia/Greenoaks, Fortune Cyber 60) all funded this cycle; BeyondTrust shipped AI Agent Security GA on Pathfinder (a Gartner MQ PAM leader) and Cisco open-sourced session-level agent-attack detection (Project Quarry).",
            action="Build your agent-governance shortlist now, before this cluster consolidates into the platform vendors.",
            tag="Agent control-plane · High",
        ),
        dict(
            headline="The AI-agent supply chain is the new attack surface — AIR Security's research puts a number on it.",
            body="AIR Security found 17,800+ public AI add-ons (6.7M installations) importing untrusted external instructions, and 'AI skills' impersonating Anthropic/OpenAI to bypass security review. This is the AI-era equivalent of a software supply-chain attack, and it has no established incumbent defense yet.",
            action="Add agent supply-chain screening (MCP servers, skills, plugins) to your AI-governance program; brief AIR Security and watch Cisco's OSS Project Quarry for detection.",
            tag="Agent supply chain · Med",
        ),
        dict(
            headline="Product security gets an EU-CRA compliance angle — Finite State's $27M Series C.",
            body="Finite State (Columbus, OH, $27M Series C, Johnson Controls/Google/Aptiv/Hitachi logos) applies AI to compiled-firmware analysis and auto-generates EU CRA/FDA/FCC compliance reports — sharply timed to the incoming Cyber Resilience Act deadline pressure on connected-device makers.",
            action="If you ship connected/embedded/medical devices, brief Finite State on automating CRA/FDA compliance and firmware vulnerability discovery.",
            tag="Product security · Med",
        ),
    ],
    topRecommendations=[
        dict(
            name="Daylight Security",
            role="AI-native MDR / managed SOC",
            action="Connect with",
            domain="SOC / security operations",
            priority="High",
            body="$80M Series B (Goldman Sachs Alternatives) at ~$400M valuation; Okta Ventures strategic; 40x YoY revenue; Miro/Lovable/LastPass/Rogo/dLocal logos; also monitors customer AI systems. The clearest AI-native MDR take-the-meeting this cycle.",
            question="How do your AI agents handle the judgment calls a human analyst would normally make, and can you share reference metrics on detection/containment speed versus your Miro or LastPass deployments?",
        ),
        dict(
            name="Bay",
            role="AI agent security platform / control-plane",
            action="Connect with",
            domain="AI governance + appsec + platform",
            priority="High",
            body="$50M total ($37M Series A Battery Ventures, Microsoft/Micron Ventures); T1 coverage (TechCrunch/VentureBeat); Micron (150K endpoints), Peloton, ClickUp, Wix logos. Execution-layer enforcement with no agent/kernel/proxy footprint.",
            question="How do you enforce agent actions at the execution layer without a persistent endpoint agent or network proxy, and what does that look like across employee devices, cloud and SaaS together?",
        ),
        dict(
            name="WhiteMatter",
            role="AI agent security / guardian-agent governance",
            action="Connect with / pilot",
            domain="AI governance + platform security",
            priority="Med-High",
            body="$24M ($20M Series A Blumberg Capital); 2.25M agents under management, 116B interactions; Vodafone, Sentara Healthcare, Concentrix, UiPath, Saviynt logos. One guardian agent per AI agent via a single gateway.",
            question="How does a dedicated guardian agent per AI agent scale without becoming a new bottleneck, and can you share reference metrics on policy enforcement across a Fortune-500 agent fleet?",
        ),
    ],
    clusterLeaders=[
        ["Control-plane", "Akto", "Primary; Lyzr OpenController; Tenet; Ultra; AIBound; Fiddler AI; Sysdig AI Defense; Armorer Labs; Northstar Security; Bay ▲; WhiteMatter ▲; AIR Security ▲; Cisco Project Quarry ▲; BeyondTrust AI Agent Security ▲"],
        ["SOC", "TENEX.AI", "Mave; Mate Security; Dropzone; Securonix ABA; Artemis Security; Frontier Security; Daylight Security ▲; Asymmetric Security ▲; Cydelphi ▲"],
        ["IAM", "Offroad", "Oasis Security; Okta Auth0 AI; Reco; IDENTOS PolicyArc; Clutch Security; Infisical; Beltic"],
        ["Endpoint", "Pluto Security", "Deep Instinct; Bloom Security; Sophos AI Defense; Traceforce"],
        ["Offensive", "Armadin", "Novee Security; CyberAGI (SAFE); Gray Swan AI; Dreadnode; 0.security; Finite State ▲; Lazarus AI ▲"],
        ["AppSec/MCP", "Protect AI", "Seal Security; Dam Secure; JFrog AI-SEC; ThreatModeler NexusAI; Arcjet ▲"],
        ["Email/Social", "Avanan AI", "DataDome AI; SlashNext AI; Apate for scam intel"],
        ["GRC", "Optro", "Zania; OneTrust AI; Vanta AI; Clearly AI; AIUC; Harbor"],
        ["DLP", "Varonis Atlas", "Harmonic Security; Nightfall AI; Hilt; Sentra"],
        ["Visibility", "Recorded Future AI", "Mandiant AI; Bitsight AI; Osavul; Astelia"],
        ["Cloud", "Wiz AI Security", "Palo Alto Prisma Cloud AI; Upwind; Sweet Security; Copperhelm"],
        ["ASPM", "Axonius Security for AI", "Discern Security; Dawnguard"],
        ["Services", "Accenture Cyber.ai", "Deloitte Cyber AI; PwC Cyber AI"],
        ["Emerging", "DataTribe", "Dream"],
    ],
    movements=dict(
        newCount=11,
        grewFrom=428,
        grewTo=total,
        newClusters=[],
        acquisition="No acquisitions this cycle. 11 net-new orgs from the 2026-11-11 .. 2026-11-14 daily scans; two raw scan rows (White Circle, JetStream Security) were duplicates of orgs already tracked in cluster A/H and dropped, and one AIR Security row collided by name with a prior distinct 'AIR Security' entry so it was disambiguated as 'AIR Security (air.security)'.",
        tierHighlights=[
            "Daylight Security (Tel Aviv) → leader / T1 — $80M Series B (Goldman Sachs); ~$400M valuation; 40x revenue; Miro/Lovable/LastPass/Rogo/dLocal",
            "Bay (Tel Aviv) → leader / T1 — $37M Series A (Battery Ventures, Microsoft/Micron); Micron/Peloton/ClickUp/Wix logos",
            "WhiteMatter (SF/Austin) → leader / T1 — $20M Series A (Blumberg); 2.25M agents under management; Vodafone/UiPath",
            "AIR Security (New York) → visionary / T2 — $50M seed (Sequoia/Greenoaks); Fortune Cyber 60; agent supply-chain research",
            "Cisco Project Quarry (San Jose) → visionary / T2 — OSS neurosymbolic agent-attack detection (Cisco AI Defense team)",
            "BeyondTrust AI Agent Security (Atlanta) → established / T2 — GA on Pathfinder; Gartner MQ PAM leader extending to agents",
            "Asymmetric Security (SF/London) → visionary / T2 — AI-native DFIR; $4.2M (Susa); insurer engagements",
            "Cydelphi (Dallas) → visionary / T2 — AI-native DFIR; Forrester analyst (Jess Burn) validated",
            "Finite State (Columbus) → leader / T2 — $27M Series C; Johnson Controls/Google/Aptiv; EU CRA compliance automation",
            "Arcjet (SF/London) → visionary / T2 — in-code runtime security; 1,000+ devs; a16z/Plural",
        ],
        t3Flags=["Lazarus AI (Boston) — Clearwing vuln scanner flagged T3: primary signal is a Business Wire press release with only light independent coverage; OSS + QBE/State Farm backing are corroborating but treat funding/claims cautiously."],
        context="11 net-new orgs (428 → " + str(total) + "). No new cluster and no cluster retired; no org moved clusters. The cycle's defining developments: (1) AI-native DFIR crystallizes with Asymmetric Security + Cydelphi; (2) Daylight Security's Goldman-Sachs-led $80M Series B marks the maturity bar for AI-native MDR; (3) the agent control-plane stays the deep-funding frontier (Bay, WhiteMatter, AIR Security — $127M combined) and gains an incumbent product line (BeyondTrust AI Agent Security) plus a Cisco OSS detection framework (Project Quarry); (4) the AI-agent supply chain emerges as a named attack surface on AIR Security's research (17,800+ risky add-ons).",
    ),
    geo="New intake spans nine metros across the US, Israel and the UK. Tel Aviv contributes the two strongest finds — Bay ($37M Series A) and Daylight Security ($80M Series B). The agent control-plane wave is geographically diffuse: Bay (Tel Aviv), WhiteMatter (SF/Austin), AIR Security (New York), BeyondTrust (Atlanta) and Cisco Project Quarry (San Jose). AI-native DFIR splits San Francisco/London (Asymmetric Security) and Dallas (Cydelphi). Product security adds Columbus OH (Finite State) and Boston (Lazarus AI). Arcjet anchors San Francisco/London for in-code runtime security. Compared to last cycle's Bay-Area-dominant intake, this week's signal is notably more Tel Aviv-weighted in the top tier.",
)

out = dict(meta=meta, clusters=clusters)
json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
print(f"\nWrote {OUT}: orgCount={total}, clusters={len(clusters)}, newCount=11")