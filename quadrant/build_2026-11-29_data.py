#!/usr/bin/env python3
"""Build the 2026-11-29 weekly quadrant data JSON from the prior (2026-11-22) report.

Adds 20 net-new orgs (2026-11-22 .. 2026-11-28 daily scans), enriches the
already-tracked Oak, updates cluster counts/summaries/recommendations and meta,
and resolves per-cluster coordinate collisions.
"""
import json
import random

PREV = "/home/csimax/ai-cyber-horizon/reports/2026-11-22-quadrant-data.json"
OUT = "/home/csimax/ai-cyber-horizon/reports/2026-11-29-quadrant-data.json"

d = json.load(open(PREV, encoding="utf-8"))

CN = {
    "A": "Agent Control-Plane / Agent Security Platform",
    "B": "AI-Native SOC / Agentic SecOps & SIEM",
    "C": "AI Identity / NHI / Agent Access Governance",
    "D": "AI-Native Endpoint Security",
    "E": "AI Offensive / Continuous Pentest & AppSec",
    "F": "LLM/GenAI AppSec, MCP & AI Runtime Security",
    "H": "AI GRC / Human-Risk / Trust & Safety / Controls",
    "I": "AI DLP / Agent Data Security",
    "K": "Cloud & Infrastructure Security AI",
}

# ---- 20 net-new orgs (each with full profile) ----
NEW = [
    dict(name="Cathedral", hq="Washington, DC, USA", tier="leader", signal="T1",
         size="Startup (seed, $1.4B valuation)", x=78.0, y=88.0, cluster="E", clusterName=CN["E"],
         isNew=True,
         note=("AI-native offensive + defensive cyber for US government/military. Founded 2026 by ex-DOGE "
               "staffers (Gavin Kliger, Luke Farritor, Marko Elez, Jack Stein); $160M at $1.4B valuation led by "
               "a16z + Sequoia (Jul 2026). Demonstrated capability: its AI agents breached Anthropic's internal "
               "systems in under 12 hours via external business software (Washington Post, Oct 26 2026). Also "
               "operates Cathedral Cyber (red team / adversary simulation). Signal T1 (WashPost/Reuters, a16z/"
               "Sequoia, demonstrated Anthropic breach, ex-DOGE team with gov access).")),
    dict(name="MindFort", hq="San Francisco, CA, USA", tier="visionary", signal="T2",
         size="Startup (seed)", x=35.0, y=80.0, cluster="E", clusterName=CN["E"],
         isNew=True,
         note=("Autonomous security agent swarms that continuously pentest web apps, APIs and now MCP servers — "
               "chaining vulns into validated findings with working PoCs and shipping fixes as PRs. Founded 2025 by "
               "Brandon Veiseh (ex-ProjectDiscovery/NetSPI) + Akul Gupta (red-teamed OpenAI/Anthropic). $3M+ seed "
               "(Soma Capital, YC S25, 468, CRV, Sandwith, Blast). Building MF-1 offensive-security model on "
               "HillClimb recursive-learning infra. <1% false-positive, MTTR in minutes; Fortune 500 + startup logos. "
               "Nov 12 2026: MCP Server Pentesting. Signal T2 (YC/Soma/CRV; benchmark claims; offensive pedigree).")),
    dict(name="Ribon", hq="Tel Aviv, Israel", tier="visionary", signal="T2",
         size="startup (pre-product)", x=24.0, y=68.0, cluster="K", clusterName=CN["K"],
         isNew=True,
         note=("Sovereign AI cloud: isolated AI infrastructure with security guarantees for governments, defence and "
               "state entities. Founded 2026 by Idan Nurick + Ehud Schneorson (ex-Paragon co-founders; Paragon sold "
               "~$900M; ex-Unit 8200). Raised ~$150-200M at $1.5B valuation via a 3-tranche structure (Sequoia via "
               "new $10B fund, Founders Fund, Zach Frankel; then General Catalyst + Vine Ventures). Pre-revenue, "
               "pre-product, no named customers. Signal T2/T3 (Globes exclusive; ex-Paragon exit record; Sequoia/FF/"
               "GC; hype-stage — no product/customers disclosed).")),
    dict(name="Mitiga AI Agent Security", hq="New York, NY, USA", tier="established", signal="T2",
         size="Mid-market", x=64.0, y=42.0, cluster="A", clusterName=CN["A"],
         isNew=True,
         note=("Existing SaaS/cloud detection-and-response vendor (~100 staff, ~$25M+ from ClearSky Security, DNX "
               "Ventures) extended into Agentic Runtime Security (Nov 19 2026). Discovers agents across homegrown "
               "(Bedrock/Azure AI Foundry), vendor (Salesforce Agentforce) and shadow-AI tools; monitors behavior vs "
               "permissions in runtime across cloud/SaaS/identity; stops/contains agents that turn malicious. Signal "
               "T2 (vendor product-line launch; no independent analyst coverage yet; T1 base in existing SaaSDR).")),
    dict(name="Heal.dev", hq="Paris, France", tier="niche", signal="T2",
         size="Startup (seed)", x=26.0, y=55.0, cluster="E", clusterName=CN["E"],
         isNew=True,
         note=("AI agent that actually runs the application in a sandboxed production replica to find bugs and "
               "security vulns that static review and predefined tests miss — deploys, signs in as multiple personas, "
               "and reports what the exploit produces. Paris; €4M seed (Mango Capital + Alven, Nov 2026). Re-scanned "
               "this cycle with corrected HQ (a prior 11-14 row was never promoted). No named customers yet. Signal "
               "T2 (credible EU VCs; differentiated runtime-behavioral testing vs static analysis).")),
    dict(name="Saviynt Zuma", hq="Los Angeles, CA, USA", tier="leader", signal="T2",
         size="Enterprise", x=82.0, y=58.0, cluster="C", clusterName=CN["C"],
         isNew=True,
         note=("Enterprise AI Identity Security Platform from Saviynt (est. 2010, >$300M ARR, FedRAMP High, Gartner MQ "
               "PAM, ~800+ enterprise customers). Three pillars: Zuma Insights (discover agents/LLMs/NHIs), Zuma "
               "Access (runtime intent-aware access evaluation to prevent privilege misuse), Zuma Governance "
               "(lifecycle, guardrails, audit evidence). Launched Jul 2026, re-promoted Nov 19. Signal T2 (established "
               "platform, Gartner MQ, FedRAMP; no independent Zuma-specific coverage yet).")),
    dict(name="Mintive (formerly MintMCP)", hq="San Francisco, CA, USA", tier="visionary", signal="T2",
         size="Startup (seed)", x=56.0, y=80.0, cluster="C", clusterName=CN["C"],
         isNew=True,
         note=("MCP gateway governing AI-agent identity, permissions and activity. Virtual MCPs create a unified "
               "access layer with audit trails + configurable governance; local Agent Monitor hooks for Claude Code, "
               "Cursor, GitHub Copilot, Codex. Founded by Jiquan Ngiam (Coursera #1 engineer, ex-Google Brain) + Vijay "
               "Vasudevan (ex-Google Brain/Snorkel). $11M (Cowboy Ventures; Coatue; angels Jeff Dean, Andrej Karpathy, "
               "Okta's Frederic Kerrest). 50+ paying customers (Ro, Braze, Coursera, Modern Treasury, U. Michigan, "
               "Stability AI); 2.5M daily agent calls; SOC 2 Type II. Signal T2 (TechCrunch, named customers, strong "
               "traction).")),
    dict(name="Guardrail Technologies", hq="Park City, UT, USA", tier="niche", signal="T3",
         size="Startup (seed)", x=30.0, y=50.0, cluster="H", clusterName=CN["H"],
         isNew=True,
         note=("AI Traffic Light for Code — real-time red/yellow/green verdict on AI-generated and human-written code "
               "(security + authorship/provenance), plus an AI Command Center for continuous agent-behavior monitoring "
               "and policy enforcement. Park City UT; founded Q2 2025 by T.J. Marlin (ex-Big4 forensics); ~$3M seed "
               "(Filter Fund); 3 issued + 6 pending patents; CDAO Tradewinds awardable (US DoD). No named customers. "
               "Signal T3 (PR-driven; patents + gov recognition but no independent traction).")),
    dict(name="BreachRx Rex Platform", hq="San Francisco, CA, USA", tier="established", signal="T2",
         size="Mid-market", x=70.0, y=40.0, cluster="B", clusterName=CN["B"],
         isNew=True,
         note=("Agentic AI incident command center for breach response and regulatory disclosure. Rex Platform "
               "(launched Jun 2026) runs a Maestro orchestration agent + domain agents (Incident Commander, Regulatory, "
               "Reporting, Document, Exercise) to keep security, legal, comms and leadership coordinated under "
               "pressure; Out-of-Band Comms (Oct 1 2026). Founded ~2020, SF; $23M+ ($15M Series A Ballistic Ventures; "
               "SYN Ventures); Kevin Mandia on board; Fortune Cyber 60 2025, SINET16, TAG Top Five. Signal T2 (Fortune "
               "Cyber 60/SINET16, Ballistic + Mandia; no named Rex customers).")),
    dict(name="NVIDIA OpenShell", hq="Santa Clara, CA, USA", tier="established", signal="T2",
         size="OSS (CNCF project)", x=74.0, y=60.0, cluster="A", clusterName=CN["A"],
         isNew=True,
         note=("Open-source AI-agent runtime sandbox — OS kernel-level controls, restricted outbound communication, "
               "credential isolation and policy enforcement without rewriting agent code; supports Codex, Claude Code, "
               "Pi, Hermes. NVIDIA (est. 1993, $3T+ market cap), now a CNCF project; GA Sep 28 2026 within the Open "
               "Agent Safety Platform; 11K+ GitHub stars, 6K+ commits, 35+ contributors (Go SDK). Signal T2 (11K+ "
               "stars, CNCF governance, verifiable OSS).")),
    dict(name="Dante Security", hq="Tel Aviv, Israel / New York, NY, USA", tier="visionary", signal="T2",
         size="Startup (seed)", x=40.0, y=75.0, cluster="A", clusterName=CN["A"],
         isNew=True,
         note=("End-to-end AI-agent monitoring and accountability — discovers every enterprise agent, traces each "
               "action back to data/systems, and assigns a named human owner per agent for audit/regulatory "
               "accountability. Founded early 2026 by Moshe Lipsker (ex-Imperva GM Israel/global R&D head). $10M seed "
               "(NFX, Alpha Drive, Inovia). First paying customers onboarding; cross-platform tests vs Anthropic/OpenAI/"
               "Meta/xAI agents. Signal T2 (CTech/TNW/Dealroom; NFX; novel human-owner accountability angle).")),
    dict(name="Shirudo (Cisco + OpenAI)", hq="San Jose, CA, USA / San Francisco, CA, USA", tier="established", signal="T1",
         size="OSS", x=72.0, y=66.0, cluster="F", clusterName=CN["F"],
         isNew=True,
         note=("Open-source eBPF runtime (BSD-2) that deploys cryptographically-signed temporary mitigations ('shields') "
               "to running Linux systems via eBPF — no restart, no waiting for patches. Codex generates targeted eBPF "
               "shields that block exploit behavior while allowing legitimate traffic; TPM hardware verification. "
               "Co-built by Cisco/Isovalent (Daniel Borkmann, KP Singh, Thomas Graf) + OpenAI (Greg Brockman); 2.1K "
               "stars (Nov 25); demoed blocking Java4Shell on live Elasticsearch. Signal T1 (The Hacker News, OpenAI "
               "blog, Linux Plumbers Conference, verifiable code, two major vendors).")),
    dict(name="Matters.AI", hq="Bangalore, India / San Francisco, CA, USA", tier="visionary", signal="T2",
         size="Startup (Pre-Series A)", x=52.0, y=72.0, cluster="I", clusterName=CN["I"],
         isNew=True,
         note=("Unified AI Security Engineer for Data — DSPM + DDR + DLP + database activity monitoring + insider risk "
               "in one autonomous platform; LLM fingerprinting + eBPF + semantic intelligence track sensitive data "
               "across cloud/SaaS/endpoint/on-prem. Bangalore/SF; formerly OptiQ.AI; $8.25M raised (Tanglin Venture "
               "Partners, IIFL, Kalaari, Endiya, Foster, Tetration); 50+ enterprise deployments (banks, brokerages, "
               "retailers, media). Signal T2 (SiliconANGLE/SecurityWeek, 50+ logos, credible backing).")),
    dict(name="aiQ Cognitive Technologies (QiD Agentic)", hq="Johannesburg, South Africa", tier="niche", signal="T2",
         size="Mid-market", x=34.0, y=58.0, cluster="C", clusterName=CN["C"],
         isNew=True,
         note=("Neuromorphic identity: facial recognition via a standard webcam generates a persistent 128-bit "
               "pseudonymous identifier, letting agent platforms verify the human principal behind an AI-agent "
               "authorization request (no biometric template matching). Johannesburg; research-originated (University "
               "of Johannesburg, 2010); QiD Agentic announced Nov 25 2026 (also QiD WhoCheck/Monitor/AgeCheck). Signal "
               "T2 (Biometric Update; research IP; NIST guidance alignment) — no enterprise logos yet.")),
    dict(name="Crux Labs", hq="New York, NY, USA", tier="visionary", signal="T2",
         size="Startup (seed)", x=48.0, y=72.0, cluster="A", clusterName=CN["A"],
         isNew=True,
         note=("AI agents that capture human expert judgment on production traces, calibrate them into automated "
               "evaluation suites, then run continuously on 100% of production traffic with real-time alerts and "
               "auto-generated fix PRs (agent drift / policy-violation detection). NYC; founded by Julie Kheyfets + "
               "Krishna Kulkarni (ex-Meta/Checkr). $6M+ seed (Benchstrength, Misneach, Analog, Pareto); SOC 2 / ISO / "
               "HIPAA; Fortune 500 in healthcare/cyber/finance. Signal T2 (Tech Funding News; compliance; "
               "oversubscribed).")),
    dict(name="Ray Security", hq="Tel Aviv, Israel", tier="visionary", signal="T2",
         size="Startup (seed)", x=56.0, y=68.0, cluster="I", clusterName=CN["I"],
         isNew=True,
         note=("Predictive data security: continuously monitors data-access patterns across users, systems and AI "
               "agents, predicts which data will be accessed, and applies adaptive protections before risk emerges. "
               "Tel Aviv; $11M seed (Venture Guides + Ibex Investors, Sep 2025); named customers incl. Cushman & "
               "Wakefield + Fortune 500 finance/healthcare/tech; WEF Technology Pioneer 2026; THN Best Cybersecurity "
               "Startup 2026. Signal T2 (SecurityWeek/Calcalist, named logos, WEF/THN validation).")),
    dict(name="Twine Security", hq="Tel Aviv, Israel", tier="visionary", signal="T2",
         size="Startup (seed)", x=50.0, y=72.0, cluster="C", clusterName=CN["C"],
         isNew=True,
         note=("AI 'digital employees' that autonomously execute cybersecurity tasks end-to-end — first product "
               "'Alex' runs IAM (provision/deprovision, access reviews, privilege-escalation triage across 27+ SaaS "
               "apps, audit logs). Tel Aviv; founded by Benny Porat (ex-Claroty co-founder); $12M seed (Ten Eleven "
               "Ventures + Dell Technologies Capital; angels Wiz's Rappaport/Reznik, Endor Labs' Badhwar); 35 staff; "
               "financial-services customers; Dark Reading Spotlight + THN Most Innovative 2026. Signal T2 (Dark "
               "Reading, THN, Ten Eleven/Dell, ex-Claroty).")),
    dict(name="Polygraf AI", hq="Austin, TX, USA", tier="visionary", signal="T2",
         size="Startup (seed)", x=44.0, y=68.0, cluster="A", clusterName=CN["A"],
         isNew=True,
         note=("Behavioral control plane for enterprise AI — inline 'IDS/IPS for AI' that monitors AI-system behavior "
               "in production, detects anomalous actions and enforces governance in real time; on-prem/air-gapped for "
               "regulated industries. Austin TX; Jay Berry; $9.5M seed (Allegis Capital, Alumni Ventures, DataPower, "
               "Domino); 27,000+ users; Cyber Defense Magazine Top InfoSec Innovator 2026; THN Most Innovative 2026. "
               "Signal T2 (CDM + THN awards, 27K users, Allegis; award-led — partly marketing).")),
    dict(name="AISLE (Cohere Cyber)", hq="Prague, Czech Republic / San Francisco, CA, USA", tier="leader", signal="T2",
         size="startup (acquired)", x=80.0, y=84.0, cluster="E", clusterName=CN["E"],
         isNew=True,
         note=("AI-native Cyber Reasoning System (CRS): thousands of parallel agents autonomously identify, triage and "
               "remediate known + zero-day application vulnerabilities; 91% true-positive (vs ~40% legacy SAST); 500+ "
               "zero-days with CVEs across 100+ codebases (~1% of 2026 global OSS CVEs). Prague + SF; Stanislav Fort "
               "(ex-Anthropic) + Ondrej Vlcek (ex-Avast CTO); $18.15M (angels Jeff Dean, Thomas Wolf, Olivier Pomel); "
               "customers OpenSSL, Chromium, cURL, ENISA, Bose, Productboard; UC Berkeley benchmark #1. ACQUIRED by "
               "Cohere (Nov 2026) to form Cohere Cyber. Signal T2 (UC Berkeley #1, named OSS customers, Cohere "
               "acquisition validates).")),
    dict(name="Swif.ai", hq="San Francisco, CA, USA", tier="niche", signal="T3",
         size="Startup (growth)", x=32.0, y=45.0, cluster="D", clusterName=CN["D"],
         isNew=True,
         note=("Unified Agent and Endpoint Management (UAEM): one control plane for MDM/UEM + AI-agent governance — "
               "discovers Shadow AI signups, enforces policy on agent actions, autonomously remediates non-compliant "
               "config and manages devices. SF; founded 2022 by KC Huang (YC S2020); 20 staff. No public funding or "
               "named customers. Signal T3 (limited coverage, early-stage; practical UAEM angle for teams not ready "
               "for a dedicated agent tool).")),
]

# ---- Enrich already-tracked Oak (not new) ----
OAK_NOTE = ("AI-native identity operating system governing humans, machines and AI agents as first-class subjects in "
            "one continuous control plane — live graph of every identity and its actual vs. granted access, AI-built "
            "risk decisions, autonomous remediation, and agents running continuous reviews/onboarding. Founded by Shai "
            "Morag (Integrity-Project→NVIDIA, Secdo→Palo Alto Networks, Ermetic→Tenable CPO) + Tal Marom (Tenable/"
            "Salesforce). $60M seed (Jul 2026) co-led by Accel, Greylock and CRV (+Hetz, AlphaDrive) — the largest "
            "seed in identity-security history; ~50 staff; GA at launch with enterprise deployments; competes with "
            "SailPoint/Saviynt. Signal T2 (SecurityWeek/Crunchbase/BankInfoSecurity; serial-founder exits; Accel/"
            "Greylock/CRV).")

for c in d["clusters"]:
    for o in c["orgs"]:
        if o["name"] == "Oak":
            o["hq"] = "Tel Aviv, Israel / San Francisco, CA, USA"
            o["note"] = OAK_NOTE

# ---- Insert new orgs into their clusters and refresh counts ----
by_id = {c["id"]: c for c in d["clusters"]}
for org in NEW:
    by_id[org["cluster"]]["orgs"].append(org)

# ---- Updated cluster summaries / recommendations (changed clusters only) ----
SUMMARIES = {
    "A": ("The agent control-plane absorbs five more entrants, confirming it is the single deepest and fastest-moving "
          "frontier. Mitiga (~$25M+ SaaS D&R vendor) extends into Agentic Runtime Security, discovering agents across "
          "Bedrock/Azure AI Foundry/Agentforce and containing malicious ones; NVIDIA open-sources OpenShell (CNCF, "
          "11K stars) as an OS-kernel-level agent sandbox; Dante Security ($10M NFX) assigns a named human owner to "
          "every agent action for accountability; Polygraf AI ($9.5M, 27K users) ships an inline 'IDS/IPS for AI' "
          "behavioral control plane; Crux Labs ($6M) turns human expert judgment into continuous agent-evaluation "
          "suites. The cluster now spans runtime sandboxing, identity, observability and enforcement — all funded in "
          "parallel."),
    "B": ("Agentic SecOps gains an incident-command layer. BreachRx Rex Platform ($23M+, Ballistic Ventures, Kevin "
          "Mandia on board; Fortune Cyber 60 / SINET16) is an agentic AI incident command center — a Maestro "
          "orchestration agent plus domain agents (Incident Commander, Regulatory, Reporting, Document) for "
          "coordinating security, legal, comms and leadership across concurrent incidents, with Out-of-Band Comms for "
          "response coordination."),
    "C": ("Agent identity reaches its defining moment. Oak (Shai Morag) raised $60M co-led by Accel/Greylock/CRV — the "
          "largest seed in identity-security history — for an AI-native Identity Operating System with a single live "
          "graph of human/machine/agent identities and autonomous remediation. Same cycle: Saviynt Zuma brings "
          "enterprise AI identity (Insights/Access/Governance, FedRAMP High, $300M ARR parent); Mintive's MCP gateway "
          "governs agent identity for Claude Code/Copilot/Cursor with 50+ customers; Twine's 'Alex' executes IAM "
          "tasks autonomously; aiQ's neuromorphic 128-bit pseudonymous ID links agents to a verifiable human "
          "principal."),
    "D": ("Endpoint gains a governance bridge. Swif.ai (YC S2020) ships Unified Agent and Endpoint Management (UAEM) — "
          "one control plane for MDM/UEM plus AI-agent discovery/governance/remediation, aimed at teams not ready for "
          "a dedicated agent-security tool. Early-stage with limited public traction."),
    "E": ("The offensive cluster is redefined by sovereign-scale and autonomous-reasoning entrants. Cathedral ($160M at "
          "$1.4B, a16z+Sequoia) builds AI-driven offensive/defensive cyber for US government/military and demonstrably "
          "breached Anthropic in <12h; AISLE (UC Berkeley #1, 91% TP, 500+ CVEs, OpenSSL/Chromium customers) was "
          "acquired by Cohere to form Cohere Cyber; MindFort (YC S25/Soma) runs autonomous pentest swarms with an "
          "in-house MF-1 offensive model and MCP-server pentesting; Heal.dev (Paris, €4M) runs applications in a "
          "sandboxed production replica to surface exploits static review misses."),
    "F": ("LLM/GenAI AppSec and runtime security go open-source at vendor scale. Shirudo (Cisco + OpenAI, T1) uses "
          "Codex to generate cryptographically-signed eBPF shields that block exploits on live systems without "
          "restart — demoed blocking Java4Shell on running Elasticsearch, TPM-verified — collapsing the patch window "
          "to minutes. 2.1K stars, BSD-2, built by Cisco/Isovalent + OpenAI."),
    "H": ("The GRC/trust cluster gains a code-provenance angle. Guardrail Technologies (~$3M, Park City UT; 3 issued + "
          "6 pending patents; CDAO Tradewinds awardable) ships 'AI Traffic Light for Code' — a red/yellow/green "
          "verdict on AI-generated and human-written code for security and authorship, plus an AI Command Center for "
          "agent-behavior monitoring. PR-led signal with no named customers."),
    "I": ("Data security consolidates into autonomous, predictive platforms. Matters.AI ($8.25M, Bangalore/SF; 50+ "
          "deployments) unifies DSPM+DDR+DLP+DAM+IRM with LLM fingerprinting and eBPF; Ray Security ($11M, Cushman & "
          "Wakefield, WEF Tech Pioneer) predicts which data will be accessed and applies adaptive controls before risk "
          "emerges. The DLP cluster is absorbing the agent-data-exposure problem."),
    "K": ("Sovereign AI infrastructure enters at pre-product scale. Ribon ($150–200M at $1.5B valuation via a 3-tranche "
          "structure: Sequoia/Founders Fund/General Catalyst, ex-Paragon founders) is building a sovereign AI cloud — "
          "isolated AI infrastructure with security guarantees for governments and defence. Pre-revenue; no product or "
          "customers disclosed."),
}
RECS = {
    "A": ("Build the control-plane shortlist now: pilot NVIDIA OpenShell as zero-cost agent sandboxing, brief Dante "
          "for agent accountability/audit, and evaluate Polygraf for a runtime behavioral layer. Owning team: AI "
          "governance + appsec + platform. Priority: High."),
    "B": ("Add Rex to the IR tooling shortlist if your team handles concurrent breaches or regulatory disclosure "
          "pressure; brief for dwell-time and notification-cycle reductions. Owning team: SOC + incident response. "
          "Priority: Med."),
    "C": ("Treat agent/NHI identity as an urgent program. Brief Oak (category-defining agent IAM) and Mintive (MCP "
          "gateway, deployable today); evaluate Saviynt Zuma if you already run Saviynt. Owning team: IAM + AI "
          "governance. Priority: High."),
    "D": ("Watch Swif.ai as a low-friction bridge from legacy UEM to agent governance; revisit when enterprise logos "
          "emerge. Owning team: endpoint. Priority: Low."),
    "E": ("The offensive-AI credibility bar has been crossed — run an autonomous red-team eval (MindFort or the "
          "emerging Cohere Cyber CRS) on crown-jewel assets this quarter; treat Cathedral's Anthropic breach as "
          "evidence that adversaries will field this capability. Owning team: red team + appsec. Priority: High."),
    "F": ("Evaluate Shirudo for emergency virtual-patching of internet-facing apps and as a stopgap while critical "
          "patches are staged — zero-cost, verifiable OSS with two major-vendor backers. Owning team: AppSec + vuln "
          "management. Priority: Med-High."),
    "H": ("Watch Guardrail's Traffic-Light signal for regulated code-provenance needs, but treat as early/unproven "
          "until independent validation. Owning team: GRC + appsec. Priority: Low."),
    "I": ("Add Matters.AI to the DLP consolidation shortlist; watch Ray Security's predictive approach for agent-heavy "
          "data access. Owning team: data governance + security architecture. Priority: Med."),
    "K": ("Track Ribon for defence/intelligence and regulated sovereign-compute programs, but treat as hype-stage "
          "until a product ships. Owning team: security architecture + cloud. Priority: Low-Med."),
}
for c in d["clusters"]:
    if c["id"] in SUMMARIES:
        c["summary"] = SUMMARIES[c["id"]]
        c["recommendation"] = RECS[c["id"]]
    c["count"] = len(c["orgs"])

# ---- Per-cluster coordinate collision resolution (rank-agnostic; keep spread) ----
random.seed(20261129)
total_unique = 0
for c in d["clusters"]:
    seen = set()
    for o in c["orgs"]:
        key = (round(o["x"], 2), round(o["y"], 2))
        while key in seen:
            o["x"] = round(o["x"] + random.uniform(-0.5, 0.5), 2)
            o["y"] = round(o["y"] + random.uniform(-0.5, 0.5), 2)
            o["x"] = max(0.0, min(100.0, o["x"]))
            o["y"] = max(0.0, min(100.0, o["y"]))
            key = (round(o["x"], 2), round(o["y"], 2))
        seen.add(key)
    total_unique += len(seen)

# ---- Meta ----
d["meta"] = {
    "title": "AI-Native Cyber Horizon — Weekly Quadrant",
    "date": "2026-11-29",
    "orgCount": sum(len(c["orgs"]) for c in d["clusters"]),
    "clusterCount": len(d["clusters"]),
    "newCount": len(NEW),
    "prevDate": "2026-11-22",
    "source": "~/ai-cyber-horizon/catalogue/catalogue.csv",
    "execSummary": [
        {
            "headline": "Cohere acquires AISLE to form 'Cohere Cyber' — frontier-lab money is now buying its way into autonomous vulnerability discovery.",
            "body": "AISLE (Prague/SF, $18.15M, UC Berkeley #1 benchmark, 91% true-positive vs ~40% legacy SAST, 500+ zero-days/CVEs, OpenSSL/Chromium/cURL customers) was acquired by Cohere (~$20B valuation) in Nov 2026 to form Cohere Cyber, HQ'd in Prague. The cyber-reasoning-system (CRS) approach — thousands of agents reasoning in parallel across whole codebases — just got an LLM-lab patron, signaling genuine category formation rather than a vendor marketing campaign.",
            "action": "Watch how Cohere Cyber prices and packages autonomous vuln discovery; book a briefing once integration and enterprise packaging are announced.",
            "tag": "AppSec · High",
        },
        {
            "headline": "Agent identity is now the deepest-funded cyber frontier — Oak's $60M (largest identity seed ever) plus Mintive, Saviynt Zuma, Twine and Dante in one week.",
            "body": "Oak (Shai Morag; Integrity-Project→NVIDIA, Secdo→PANW, Ermetic→Tenable) raised a $60M seed co-led by Accel/Greylock/CRV — the largest seed in identity-security history — for an AI-native Identity Operating System governing humans, machines and AI agents. Same cycle: Mintive's MCP gateway (50+ customers, 2.5M daily agent calls), Saviynt Zuma (enterprise AI identity, FedRAMP High), Twine's 'Alex' IAM digital-employee, and Dante's human-owner accountability.",
            "action": "Stand up an agent-identity/NHI program now; shortlist Oak (agent IAM) and Mintive (MCP gateway) for briefings this week.",
            "tag": "Agent identity · High",
        },
        {
            "headline": "Offensive AI crosses into sovereign/military scale — Cathedral's $160M at $1.4B from a16z + Sequoia.",
            "body": "Cathedral (Washington DC, ex-DOGE founders) raised $160M at $1.4B (a16z + Sequoia) to build AI-driven offensive/defensive cyber for US government/military — and reported its agents breached Anthropic's internal systems in under 12 hours through external business software (Washington Post, Oct 26). Offensive AI is no longer a commercial red-team niche; it is now a national-security capability.",
            "action": "Treat this as a wake-up call: assume adversaries will field autonomous offensive AI, and run an autonomous red-team eval of your crown-jewel assets.",
            "tag": "Offensive AI · High",
        },
        {
            "headline": "Runtime security goes open-source and drops the patch window — NVIDIA OpenShell (CNCF) + Cisco/OpenAI Shirudo.",
            "body": "Two major-vendor OSS runtime launches landed the same week: NVIDIA OpenShell (CNCF, 11K stars) sandboxes AI agents at the OS kernel level, and Shirudo (Cisco + OpenAI, 2.1K stars, T1) uses Codex to generate eBPF 'shields' that block exploits on live systems without restarts — collapsing the days-to-weeks patch window to minutes for critical vulnerabilities.",
            "action": "Pilot OpenShell for agent sandboxing and evaluate Shirudo for emergency virtual-patching of internet-facing apps; both are zero-cost, verifiable OSS.",
            "tag": "Runtime security · Med-High",
        },
        {
            "headline": "The data-security and incident-response long tail consolidates — Matters.AI (unified DSPM), Ray Security (predictive), BreachRx Rex (agentic IR).",
            "body": "Matters.AI ($8.25M, 50+ deployments) folds DSPM+DDR+DLP+DAM+IRM into one AI-native platform; Ray Security ($11M, Cushman & Wakefield, WEF Tech Pioneer) predicts data access and applies protections before risk; BreachRx ($23M+, Ballistic, Kevin Mandia) launches Rex, an agentic incident-command center for concurrent incidents. Data security and breach response are absorbing agentic AI.",
            "action": "Add Matters.AI to the DLP shortlist and Rex to the IR tooling shortlist; track predictive data security as a category to watch.",
            "tag": "Data/IR · Med",
        },
    ],
    "topRecommendations": [
        {
            "name": "Oak",
            "role": "AI-native Identity Operating System (agent/human/machine IAM)",
            "action": "Connect with",
            "domain": "Identity & agent access",
            "priority": "High",
            "body": "Shai Morag's fourth act (Secdo→PANW, Ermetic→Tenable); $60M seed co-led by Accel/Greylock/CRV — the largest seed in identity-security history; GA at launch with enterprise deployments; a single live graph of every identity's actual vs. granted access with autonomous remediation. Category-defining for the agentic-IAM gap.",
            "question": "How fast can Oak map and govern our existing human + machine + agent identities against our current IGA, and does it replace or sit alongside SailPoint/Saviynt?",
        },
        {
            "name": "Mintive (formerly MintMCP)",
            "role": "MCP gateway / agent identity & access governance",
            "action": "Connect with / pilot",
            "domain": "AI governance + appsec",
            "priority": "High",
            "body": "$11M (Cowboy; angels Jeff Dean, Andrej Karpathy, Frederic Kerrest); 50+ paying customers (Ro, Braze, Coursera, Modern Treasury); 2.5M daily agent calls; SOC 2 Type II; local hooks for Claude Code/Cursor/Copilot/Codex. The most deployable answer to 'govern the agents my developers already use'.",
            "question": "Can Mintive enforce our existing least-privilege and DLP policies across Claude Code, Copilot and Codex today, and what does the audit trail look like for a SOC reviewer?",
        },
        {
            "name": "Shirudo (Cisco + OpenAI)",
            "role": "Open-source eBPF virtual patching / runtime exploit blocking",
            "action": "Adopt / pilot",
            "domain": "Vulnerability management + AppSec",
            "priority": "Med-High",
            "body": "T1: The Hacker News, OpenAI blog, Linux Plumbers Conference; 2.1K stars BSD-2; Codex-generated cryptographically-signed eBPF shields (TPM-verified) block exploits on running systems without restart — demoed blocking Java4Shell on live Elasticsearch; co-built by Cisco/Isovalent + OpenAI.",
            "question": "What is the coverage ceiling and production-safety bar for auto-generated shields, and can we deploy it as a stopgap while a critical patch is staged?",
        },
    ],
    "clusterLeaders": [
        ["Control-plane", "Akto",
         "Primary; Lyzr OpenController; Tenet; Fiddler AI; Sysdig AI Defense; Bay; WhiteMatter; AIR Security; Cisco Project Quarry; BeyondTrust AI Agent Security; Mitiga AI Agent Security ▲; NVIDIA OpenShell ▲; Dante Security ▲; Polygraf AI ▲; Crux Labs ▲"],
        ["SOC", "TENEX.AI",
         "Mave; Mate Security; Dropzone; Securonix ABA; Artemis Security; Daylight Security; Asymmetric Security; Cydelphi; BlinkOps (BlinkOS); BreachRx Rex Platform ▲"],
        ["IAM", "Oak",
         "Oasis Security; Okta Auth0 AI; Reco; IDENTOS PolicyArc; Clutch Security; Infisical; Beltic; Saviynt Zuma ▲; Mintive ▲; Twine Security ▲; aiQ ▲"],
        ["Endpoint", "Pluto Security",
         "Deep Instinct; Bloom Security; Sophos AI Defense; Traceforce; Swif.ai ▲"],
        ["Offensive", "Armadin",
         "Novee Security; CyberAGI (SAFE); Gray Swan AI; Dreadnode; 0.security; Finite State; Terra Security; Xint (Theori); Cathedral ▲; AISLE (Cohere Cyber) ▲; MindFort ▲; Heal.dev ▲"],
        ["AppSec/MCP", "Protect AI",
         "Seal Security; Dam Secure; JFrog AI-SEC; ThreatModeler NexusAI; Arcjet; Shirudo (Cisco+OpenAI) ▲"],
        ["Email/Social", "Avanan AI",
         "DataDome AI; SlashNext AI; Apate for scam intel"],
        ["GRC", "Optro",
         "Zania; OneTrust AI; Vanta AI; Clearly AI; AIUC; Harbor; Guardrail Technologies ▲"],
        ["DLP", "Varonis Atlas",
         "Harmonic Security; Nightfall AI; Hilt; Sentra; Matters.AI ▲; Ray Security ▲"],
        ["Visibility", "Recorded Future AI",
         "Mandiant AI; Bitsight AI; Osavul; Astelia"],
        ["Cloud", "Wiz AI Security",
         "Palo Alto Prisma Cloud AI; Upwind; Sweet Security; Copperhelm; Applied Compute (PANW); Ribon ▲"],
        ["ASPM", "Axonius Security for AI",
         "Discern Security; Dawnguard"],
        ["Services", "Accenture Cyber.ai",
         "Deloitte Cyber AI; PwC Cyber AI"],
        ["Emerging", "DataTribe",
         "Dream"],
    ],
    "movements": {
        "newCount": 20,
        "grewFrom": 452,
        "grewTo": 472,
        "newClusters": [],
        "acquisition": ("Cohere acquired AISLE to form Cohere Cyber (global HQ Prague) — the cycle's defining M&A "
                        "signal: frontier-lab consolidation of autonomous vulnerability discovery. No other "
                        "acquisitions this cycle. 20 net-new orgs from the 2026-11-22 .. 2026-11-28 daily scans; "
                        "ACH-0482 'Heal.dev' was a re-discovery of a prior (11-14) scan that was never promoted, "
                        "and ACH-0486 'Oak' was a re-scan of the already-tracked Oak (enriched with its $60M Accel/"
                        "Greylock/CRV seed)."),
        "tierHighlights": [
            "Cathedral (Washington DC) → leader / T1 — $160M at $1.4B (a16z + Sequoia); breached Anthropic in <12h; ex-DOGE founders; gov/military offensive+defensive AI",
            "AISLE → Cohere Cyber (Prague/SF) → leader / T2 — UC Berkeley #1; 91% TP (vs ~40% SAST); 500+ CVEs; OpenSSL/Chromium/cURL customers; Cohere acquisition",
            "Oak (Tel Aviv/SF) → visionary / T2 (enriched, not new) — $60M seed co-led Accel/Greylock/CRV, largest seed in identity-security history",
            "Mintive (SF) → visionary / T2 — $11M; 50+ customers; 2.5M daily agent calls; SOC 2",
            "Saviynt Zuma (LA) → leader / T2 — enterprise AI identity; FedRAMP High; $300M ARR parent",
            "Shirudo (Cisco+OpenAI) → established / T1 — OSS eBPF shields; 2.1K stars; Greg Brockman + Cisco/Isovalent",
            "NVIDIA OpenShell (Santa Clara) → established / T2 — CNCF; 11K stars; OS-kernel agent runtime sandbox",
            "BreachRx Rex (SF) → established / T2 — $23M+; Ballistic; Kevin Mandia; Fortune Cyber 60",
            "MindFort (SF) → visionary / T2 — YC S25/Soma; autonomous pentest swarms; in-house MF-1 offensive model",
            "Matters.AI (Bangalore/SF) → visionary / T2 — $8.25M; 50+ deployments; unified DSPM+DDR+DLP",
            "Ray Security (Tel Aviv) → visionary / T2 — $11M; Cushman & Wakefield; WEF Technology Pioneer 2026",
            "Twine Security (Tel Aviv) → visionary / T2 — $12M; Ten Eleven/Dell; 'Alex' IAM digital employee",
            "Dante Security (Tel Aviv/NY) → visionary / T2 — $10M NFX; human-owner agent accountability",
            "Mitiga (NYC) → established / T2 — Agentic Runtime Security line on a $25M+ SaaS D&R vendor",
            "Ribon (Tel Aviv) → visionary / T2 — $150–200M pre-product at $1.5B; Sequoia/Founders Fund/General Catalyst; sovereign AI cloud",
        ],
        "t3Flags": [
            "Guardrail Technologies (Park City, UT) — T3: ~$3M seed, 3 issued + 6 pending patents and CDAO Tradewinds, but no named customers or independent reviews — award/PR-led, treat cautiously.",
            "Swif.ai (San Francisco) — T3: YC S2022, 20 staff, no disclosed funding or named customers; UAEM positioning is early — watch, don't brief.",
            "Ribon (Tel Aviv) — T2/T3 borderline: $150–200M pre-product raise at $1.5B rests on ex-Paragon pedigree and Sequoia/Founders Fund/General Catalyst; no product, revenue or customers disclosed — hype-stage.",
        ],
        "context": ("20 net-new orgs (452 → 472); Oak re-scanned and enriched (not new), Heal.dev re-scanned from a "
                    "prior never-promoted row. No cluster created or retired. Defining developments: (1) Cohere's "
                    "acquisition of AISLE makes autonomous vulnerability discovery a frontier-lab play; (2) agent "
                    "identity — Oak's $60M largest-ever identity seed + Mintive's MCP gateway + Saviynt Zuma — is the "
                    "deepest-funded frontier; (3) offensive AI reaches sovereign scale via Cathedral's $160M a16z/"
                    "Sequoia raise and its demonstrated Anthropic breach; (4) runtime security goes open-source at "
                    "vendor scale (NVIDIA OpenShell + Cisco/OpenAI Shirudo); (5) data-security and IR consolidate via "
                    "Matters.AI, Ray Security and BreachRx Rex."),
    },
    "geo": ("This cycle's 20 net-new orgs span the US, Israel, the Czech Republic, France, India and South Africa, "
            "anchored by a Tel Aviv / US-dual-HQ pattern. The defining M&A is European-led (Cohere Cyber, global HQ "
            "Prague) drawing on AISLE's Prague/SF roots. Offensive AI splits between Washington DC (Cathedral, "
            "defence-scale) and San Francisco (MindFort, AISLE). Agent identity is Tel Aviv/NY/SF-heavy — Oak and "
            "Dante split Tel Aviv/New York, Mintive is San Francisco, Saviynt Zuma is Los Angeles. Runtime security "
            "is Bay Area open-source (NVIDIA OpenShell Santa Clara; Shirudo San Jose/SF). Data security diversifies "
            "to Bangalore (Matters.AI) and Tel Aviv (Ray Security); a rare African entrant appears in Johannesburg "
            "(aiQ QiD Agentic), and sovereign AI infrastructure is Tel Aviv-based (Ribon). Compared to last cycle's "
            "San-Francisco-led top signal, the frontier has widened east and south."),
}

d["meta"]["orgCount"] = sum(len(c["orgs"]) for c in d["clusters"])

json.dump(d, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- Report verification ----
uniq_report = []
for c in d["clusters"]:
    pts = {(round(o["x"], 2), round(o["y"], 2)) for o in c["orgs"]}
    uniq_report.append((c["id"], len(pts), len(c["orgs"])))
print("Wrote", OUT)
print("orgCount =", d["meta"]["orgCount"], "| clusterCount =", d["meta"]["clusterCount"], "| newCount =", d["meta"]["newCount"])
for cid, u, n in uniq_report:
    pct = round(100 * u / n, 1)
    flag = "  <-- CHECK" if pct < 90 else ""
    print(f"  cluster {cid}: {u}/{n} unique ({pct}%){flag}")