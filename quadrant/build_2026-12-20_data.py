#!/usr/bin/env python3
"""Build the 2026-12-20 weekly quadrant data JSON from the prior (2026-12-13) report.

Adds 25 net-new orgs from daily scans 2026-12-14 .. 2026-12-20.
Base = 498 orgs; this week adds 25 -> 523.
"""
import json
import random

random.seed(20261220)

PREV = "/home/csimax/ai-cyber-horizon/reports/2026-12-13-quadrant-data.json"
OUT = "/home/csimax/ai-cyber-horizon/reports/2026-12-20-quadrant-data.json"

d = json.load(open(PREV, encoding="utf-8"))

CN = {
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
    "N": "AI Security Posture Management (ASPM) / Shadow AI Governance",
}

NEW = [
    # ---- Cluster A: Agent Control-Plane / Agent Security Platform ----
    dict(name="Sphex", hq="Cambridge, United Kingdom", tier="visionary", signal="T2",
         size="Startup (pre-seed)", x=24.0, y=86.0, cluster="A", clusterName=CN["A"], isNew=True,
         note=("Deterministic (non-AI) agent control infrastructure: replaces probabilistic AI guardrails with "
               "formal-methods policy enforcement at the execution boundary, plus an AI red-teaming engine and a "
               "tamper-proof audit ledger. Thesis: 'AI to attack, determinism to defend' — probabilistic supervision "
               "inherits the same blind spots it guards. Cambridge, UK; £2M pre-seed (Nov 2026) led by Twin Path Ventures "
               "+ January Ventures; CTO Santiago Zanella-Béguelin (FIDES, NeurIPS 2026; CRYPTO Test-of-Time), CEO Dan Jones "
               "(MITRE/OWASP advisor, ex-Microsoft AI Red Team). No customers yet. Signal T2 (research pedigree + NeurIPS + "
               "angel backing; no traction).")),
    dict(name="Guard0", hq="San Francisco, CA, USA", tier="niche", signal="T2",
         size="Startup (seed)", x=30.0, y=66.0, cluster="A", clusterName=CN["A"], isNew=True,
         note=("Accountability engine / agent discovery: finds every AI agent across laptops, SaaS and codebases, maps what "
               "each can reach, and records ownership — agentless (no endpoint agent). Free tier (3 agents); team plan "
               "$416/mo. Founded 2026 by Jayesh Ahire (ex-Traceable, AWS AI Hero, OWASP crAPI) + Aman Bansal. Backed by "
               "Operators Studio + Sparrow Capital. 15,000 community sign-ups reported. Signal T2 (OSS/founder credibility, "
               "15K signups; no enterprise logos).")),
    dict(name="Shepherd", hq="Stanford, CA, USA", tier="visionary", signal="T2",
         size="Research (OSS)", x=18.0, y=90.0, cluster="A", clusterName=CN["A"], isNew=True,
         note=("Reversible agent execution framework (Stanford/CSAIL research, MIT OSS): turns an AI agent's execution into a "
               "Git-like reversible trace, enabling 'meta-agents' that create, observe, fork and revert worker agents "
               "(runtime intervention, counterfactual optimization, tree-search RL). Rollback 5x faster than docker "
               "checkpoint. arXiv 2605.10913 (Manning co-author); IEEE Spectrum coverage. Signal T2 (peer-reviewed research; "
               "not a product).")),
    dict(name="OverMind AI", hq="London, United Kingdom", tier="niche", signal="T2",
         size="Startup (seed)", x=34.0, y=68.0, cluster="A", clusterName=CN["A"], isNew=True,
         note=("Supervision layer for agentic AI in regulated industries (legal, defence, healthtech, fintech): SDK monitors "
               "non-deterministic agent behavior in production and adapts detection as the agent learns; enables per-company "
               "fine-tuned small models. £2M ($2.3M) seed led by Osney Capital (Feb 2026). Founded 2025 by Tyler Edwards "
               "(CEO, ex-MI5/MI6/GCHQ AI), Akhat Rakishev, Sam Brunt. Forbes coverage. Signal T2 (ex-intelligence founder + "
               "Forbes; no named customers).")),
    dict(name="Akamai Agent Security", hq="Cambridge, MA, USA", tier="established", signal="T2",
         size="Enterprise (product line)", x=82.0, y=56.0, cluster="A", clusterName=CN["A"], isNew=True,
         note=("Cross-platform agent governance from Akamai (NASDAQ: AKAM, ~$4B rev): discovers and governs agents across AWS "
               "Bedrock, Microsoft Foundry, Google Vertex AI and Salesforce plus employee-built/used agents — one identity, "
               "one policy, one audit trail via a shared agent-intelligence layer (pairs with Workforce Protector, from the "
               "LayerX acquisition). Announced Dec 1 2026, GA Q1 2027. Led by Mani Sundaram (EVP). Signal T2 (incumbent "
               "distribution; no named customers/benchmarks yet).")),
    dict(name="Arrakis Security", hq="Tel Aviv, Israel", tier="niche", signal="T2",
         size="Startup (seed)", x=30.0, y=64.0, cluster="A", clusterName=CN["A"], isNew=True,
         note=("Behavioral (UEBA-for-agents) monitoring: discovers AI agents, builds behavioral baselines, and blocks "
               "suspicious actions (exfiltration, privilege abuse) in real time. $8M seed (Aug 2026) led by Hetz Ventures + "
               "angels Mati Staniszewski (ElevenLabs), Ofer Smadari (Torq), Amitai Ratzon (Pentera). Founded 2026 by Tal Baron, "
               "Omer Efrat, Ron Shani (ex-Torq, ex-Palantir). Signal T2 (operator pedigree; no product/customers public).")),
    dict(name="Perplexity Guardian 1 Decider", hq="San Francisco, CA, USA", tier="visionary", signal="T2",
         size="Enterprise (product launch)", x=56.0, y=80.0, cluster="A", clusterName=CN["A"], isNew=True,
         note=("Security decision model from Perplexity AI (~$9B): screens logs and AI-agent sessions for prompt injection, "
               "data exfiltration, phishing and policy violations, returning calibrated probability scores in a single "
               "forward pass at $0.02/M tokens. OSS companion tools Numbat (endpoint agent monitoring) + Gleaner (offline "
               "screening). 0.9229 AUPRC (SecDetect); 0.8136 avg across 48 external benchmarks. Signal T2 (VentureBeat + "
               "published benchmarks + OSS; single-company, not independently lab-verified).")),
    dict(name="DELTIC AI (Zhihui Huaqing)", hq="Beijing, China", tier="niche", signal="T3",
         size="Startup (Pre-A)", x=28.0, y=46.0, cluster="A", clusterName=CN["A"], isNew=True,
         note=("Sovereign enterprise AI security gateway (operating brand of Beijing Zhihui Huaqing Technology): managed "
               "gateway combining model procurement, deployment security, safety evaluation and compliance for regulated "
               "Chinese sectors (finance, energy, government). Pre-A (~$2-10M) led by Xinglian Capital + Guojun VC; 30-50 "
               "enterprise/government clients. Signal T3 (press-release coverage only; undisclosed funding; no independent "
               "verification).")),

    # ---- Cluster B: AI-Native SOC ----
    dict(name="Sattrix Information Security", hq="Ahmedabad, Gujarat, India", tier="established", signal="T3",
         size="Public company", x=64.0, y=38.0, cluster="B", clusterName=CN["B"], isNew=True,
         note=("NewEvol 2.0 AI-native SOC with local (on-prem) LLM deployment for data-sovereignty markets (government, "
               "defence, regulated). BSE-listed (SATTRIX), ~$34M mkt cap; FY25-26 revenue ₹60.8 Cr (~$7.3M), +36.3% YoY; "
               "CREST-certified; ops across India, ME, US, SE Asia. Signal T3 (press-release + verifiable financials).")),
    dict(name="AiSOC", hq="Atlanta, GA, USA", tier="niche", signal="T2",
         size="Startup (OSS)", x=28.0, y=58.0, cluster="B", clusterName=CN["B"], isNew=True,
         note=("Open-source (MIT) AI SOC: alert fusion, LLM-agent triage across 7,409 rules, MITRE ATT&CK investigation, "
               "replayable decision ledger; self-hosted, CPU-only, no API keys; ships an MCP server. Human-approves-default "
               "model. 2.4K GitHub stars, 1,023 commits. Created by Beenu Arora (Cyble CEO). Signal T2 (transparent "
               "methodology + MSSP deployments).")),

    # ---- Cluster C: AI Identity / NHI ----
    dict(name="VERIMORPH", hq="Unknown (CDU Global)", tier="niche", signal="T3",
         size="Research (OSS)", x=16.0, y=60.0, cluster="C", clusterName=CN["C"], isNew=True,
         note=("AI-driven adaptive credential-lifetime framework: dynamically shortens password/API-key/secret lifespans when "
               "threat indicators spike, making stolen credentials worthless in minutes. Research by Dr. Ishinavo at CDU "
               "Global; MIT prototype validated in 4,000 simulated thefts at 11 risk levels. Signal T3 (academic/simulated; "
               "no production validation yet).")),
    dict(name="HODOR", hq="Paris, France", tier="niche", signal="T2",
         size="Startup (seed)", x=36.0, y=70.0, cluster="C", clusterName=CN["C"], isNew=True,
         note=("MCP security gateway / agent-era IAM: sits between agent harnesses and SaaS, issuing per-agent non-human "
               "identities with SSO (SAML/OIDC), SCIM sync, payload-level tool-call policies and an immutable audit trail "
               "across 100+ apps. Backed by Hexa (Paris studio); founded by Karim Boussetta + Timothé Husson. Signal T2 "
               "(enterprise features out of the box; no named customers).")),

    # ---- Cluster E: AI Offensive / Continuous Pentest & AppSec ----
    dict(name="Penti", hq="Boca Raton, FL, USA", tier="niche", signal="T3",
         size="Startup (bootstrapped)", x=32.0, y=54.0, cluster="E", clusterName=CN["E"], isNew=True,
         note=("Continuous agentic external pentesting: thousands of concurrent AI agents run OWASP/PTES chains (recon → "
               "exploitation → reporting) with human validation; SOC 2 Type II + Vanta integration. ~16 employees; "
               "bootstrapped (spun out of services firm Securily, 2026); Google grant; advisors incl. Alex Ionescu "
               "(CrowdStrike CTO). Signal T3 (G2/Trustpilot 4.4; no named enterprise logos).")),
    dict(name="Cycode", hq="New York, NY / Tel Aviv, Israel", tier="leader", signal="T2",
         size="Mid (Series B)", x=72.0, y=76.0, cluster="E", clusterName=CN["E"], isNew=True,
         note=("Cycode Offensive Security closes the prove-fix-verify loop: ASM + DAST + API security + Cycode Red white-box "
               "agentic pentesting in one platform. Agents read code, execute multi-step attacks, generate fixes and retest "
               "until the attack fails. $81M total; 2026 Gartner MQ Visionary (AST), Frost Radar leader, Forrester Strong "
               "Performer; Fortune 500 base; ~200 employees. Signal T2 (HackerOne 99th percentile; 61 vulns in 3 OSS "
               "projects; Gartner/Frost/Forrester).")),
    dict(name="Exponential Security Labs", hq="Tübingen, Germany", tier="niche", signal="T2",
         size="Startup (pre-seed)", x=20.0, y=78.0, cluster="E", clusterName=CN["E"], isNew=True,
         note=("Self-improving red-team and guardrail agents for frontier agentic AI: autonomous research systems that find "
               "and fix vulnerabilities in agentic deployments. Pre-seed led by Mätch VC; founded 2026 by Maksym "
               "Andriushchenko (ELLIS Institute Tübingen AI Safety PI) + team. Signal T2 (academic credibility; pre-revenue, "
               "no product).")),
    dict(name="Google Gemini Titanium", hq="Mountain View, CA, USA", tier="leader", signal="T1",
         size="Enterprise (model launch)", x=86.0, y=92.0, cluster="E", clusterName=CN["E"], isNew=True,
         note=("Google DeepMind's first dedicated frontier cyber model (Dec 16 2026): end-to-end vuln discovery, "
               "exploitability assessment, auto-patching, reverse engineering and autonomous pentesting. Found 100+ critical "
               "vulns in 48h; 40% fewer tool calls than Gemini 4 Neon; SEC-bench Pro 92.2%. Restricted access (Chrome, "
               "Android, Wiz, Mandiant testers). Led by Raluca Ada Popa. Signal T1 (independent coverage + published "
               "benchmarks + Wiz case study).")),
    dict(name="Irregular", hq="Tel Aviv, Israel / San Francisco, CA, USA", tier="leader", signal="T1",
         size="Startup (unicorn)", x=76.0, y=90.0, cluster="E", clusterName=CN["E"], isNew=True,
         note=("Frontier AI security lab: independently evaluates how frontier models change the cyber threat landscape "
               "before release, working with OpenAI, Anthropic, Google DeepMind, Meta and governments. $200M Series B (Dec 15 "
               "2026) at $1.5B led by Greenoaks + Thrive + Sequoia; $280M total. Founded 2023 as Pattern Labs (CEO Dan "
               "Lahav). Demonstrated Feb→Jun 2026 capability jump (0% → reliable, ~$20). Signal T1 (multi-lab partnerships + "
               "$1.5B valuation + named incidents).")),
    dict(name="Tenzai", hq="Menlo Park, CA, USA / Tel Aviv, Israel", tier="leader", signal="T2",
         size="Startup (seed)", x=60.0, y=82.0, cluster="E", clusterName=CN["E"], isNew=True,
         note=("Autonomous AI hackers that continuously test enterprise apps; launched Tenzai 72 (72-hour autonomous "
               "engagement, Dec 16 2026). $75M seed from Greylock, Battery, Lux Capital, Swish Ventures; 64 employees. First "
               "autonomous system in top 1% of global CTF (125K+); Fortune 500 deployment; Palo Alto Networks collaboration; "
               "CRN 10 Hottest AI-Native Security Startups 2026. Signal T2 (CRN editorial + top VCs + Fortune 500).")),

    # ---- Cluster F: LLM/GenAI AppSec, MCP & Runtime ----
    dict(name="ProofLayer (SineWave AI)", hq="San Francisco, CA, USA", tier="niche", signal="T2",
         size="Startup (seed)", x=46.0, y=72.0, cluster="F", clusterName=CN["F"], isNew=True,
         note=("Three-product AI security platform: MIT OSS coding-agent scanner (~8K npm users, air-gapped); MCP Runtime "
               "Security (inline prompt-injection/tool-abuse/exfil detection during inference); automated adaptive red "
               "teaming with SOC 2 / NIST AI RMF / EU AI Act / ISO 42001 evidence. Named logos incl. Microsoft, Oracle, "
               "SUSE, Uber, Schneider Electric. Signal T2 (named customers + OSS adoption; no ARR disclosed).")),

    # ---- Cluster H: AI GRC ----
    dict(name="PromptArmor", hq="San Francisco, CA, USA", tier="niche", signal="T2",
         size="Startup (seed)", x=30.0, y=62.0, cluster="H", clusterName=CN["H"], isNew=True,
         note=("AI third-party/vendor risk intelligence: scans vendors for new AI features and policy changes, tests for "
               "indirect prompt injection, monitors third-party AI assets. Founded 2023 by Shankar Krishnan + Vikram "
               "Jayanthi; YC W24. Discovered critical SlackAI prompt-injection flaw (Aug 2026). Signal T2 (YC + real vuln "
               "disclosure; no named customers).")),
    dict(name="Strike Graph", hq="Seattle, WA, USA", tier="established", signal="T2",
         size="Mid (Series A)", x=58.0, y=46.0, cluster="H", clusterName=CN["H"], isNew=True,
         note=("Integration AI (Nov 18 2026) automates continuous compliance evidence collection: connects existing security "
               "tools, auto-maps evidence to SOC 2 / ISO 27001 / HIPAA, generates audit-ready trails. $27.4M total (BAMCAP); "
               "~50 employees; established customer base. Signal T2 (funding + established base + GeekWire).")),

    # ---- Cluster K: Cloud & Infrastructure Security AI ----
    dict(name="Gambit Security", hq="Tel Aviv, Israel", tier="leader", signal="T1",
         size="Startup (Series A)", x=56.0, y=72.0, cluster="K", clusterName=CN["K"], isNew=True,
         note=("Cyber Resilience Posture Management (CRPM): the Balens platform continuously maps infrastructure, security "
               "tools and backups, validating the entire recovery path (only 5% of enterprise systems are truly "
               "ransomware-resilient). $61M seed+Series A led by Spark Capital, Kleiner Perkins, Cyberstarts. Founded 2024 "
               "by Unit 8200 veterans (ex-Sentra). Early adopters report 10% cloud-storage savings. Signal T1 (top VCs + "
               "early traction + category-defining).")),
    dict(name="TigerByte Cyber", hq="Hanover, NH, USA", tier="niche", signal="T2",
         size="Startup (seed)", x=38.0, y=50.0, cluster="K", clusterName=CN["K"], isNew=True,
         note=("Hardware-enforced cyber protection (Cyber Protection Suite) for AI/edge devices where software security can't "
               "run: data validation, DPI, segmentation, post-quantum encryption in one module for aircraft, drones, "
               "satellites, autonomous vehicles. $3M seed (Hale Capital + Tenon VC); $7M+ contracts with US Space Force, "
               "Navy, DARPA; DARPA-derived tech (was WebSensing). Signal T2 (gov contracts + SecurityWeek).")),

    # ---- Cluster M: Emerging ----
    dict(name="MLCommons Agentic Security 1.0", hq="Wakefield, MA, USA", tier="established", signal="T2",
         size="Standards body (benchmark)", x=48.0, y=56.0, cluster="M", clusterName=CN["M"], isNew=True,
         note=("First standardised benchmark for agentic-AI security (Dec 16 2026): tests LLMs against 6 harm classes via 5 "
               "agentic attack mechanisms with a non-LLM deterministic evaluator (Candela platform, member-run). Baseline "
               "across 13 frontier models / 8,476 runs: 29.2% of agent tasks yielded the forbidden action. Signal T2 "
               "(MLCommons authority; published methodology).")),
    dict(name="Sablefell", hq="London, United Kingdom", tier="niche", signal="T2",
         size="Startup (pre-seed)", x=22.0, y=76.0, cluster="M", clusterName=CN["M"], isNew=True,
         note=("Sovereign AI defense: custom, autonomously-improving defensive models trained per-organization on its own "
               "network (inverting 'train once, deploy everywhere') — aimed at European sovereign cyber independence. $7M "
               "pre-seed led by Balderton (Revent, Seedcamp, Entrepreneurs First). Founded 2026 by Daniel Pointon (ex-Palantir "
               "defence) + Dr. Felix Laumann (ex-Mimecast AI). Signal T2 (Balderton + Sky News; pre-product, no customers).")),
]

# --- Append new orgs to clusters, enforcing per-cluster unique (x,y) ---
by_id = {c["id"]: c for c in d["clusters"]}

for o in NEW:
    c = by_id[o["cluster"]]
    # ensure unique (x,y) within cluster
    used = {(round(x["x"], 2), round(x["y"], 2)) for x in c["orgs"]}
    x, y = o["x"], o["y"]
    nudge = 0
    while (round(x, 2), round(y, 2)) in used:
        nudge += 1
        x = o["x"] + (nudge * 0.3)
        y = o["y"] + (nudge * 0.2)
    o["x"] = round(x, 2)
    o["y"] = round(y, 2)
    c["orgs"].append(o)
    c["count"] = len(c["orgs"])

# --- Update meta ---
m = d["meta"]
m["date"] = "2026-12-20"
m["prevDate"] = "2026-12-13"
m["orgCount"] = sum(c["count"] for c in d["clusters"])
m["clusterCount"] = len(d["clusters"])
m["newCount"] = len(NEW)
m["source"] = "~/ai-cyber-horizon/catalogue/catalogue.csv"

m["execSummary"] = [
    {"headline": "Frontier AI security crosses the unicorn threshold — Irregular hits $1.5B, Google ships Titanium.",
     "body": "Irregular raised a $200M Series B at a $1.5B valuation (Greenoaks/Thrive/Sequoia) to independently evaluate how frontier models change the cyber threat landscape, working with OpenAI, Anthropic, DeepMind and Meta. The same week Google DeepMind released Gemini Titanium, the first dedicated frontier cyber model, which found 100+ critical vulns in 48 hours. Frontier-security evaluation is now a funded, restricted-access capability tier.",
     "action": "Brief Irregular this week; its Feb→June capability-jump data is the board-level risk signal to anchor 2027 AI-risk planning.",
     "tag": "Frontier AI security · High"},
    {"headline": "Autonomous offensive AI commoditises — Tenzai ($75M) and Cycode Red close the loop.",
     "body": "Tenzai launched autonomous AI hackers (Tenzai 72) on a $75M seed (Greylock/Battery/Lux) and is the first autonomous system in the top 1% of global CTF. Cycode unified ASM + DAST + agentic pentesting into a prove-fix-verify loop (HackerOne 99th percentile). Offensive AI has moved from demo to a vendor-backed, continuously-operating category.",
     "action": "Pilot Tenzai or Cycode for continuous external/application attack-surface validation; benchmark against your current pentest vendor.",
     "tag": "Offensive AI · High"},
    {"headline": "Cyber resilience becomes AI-native — Gambit Security defines CRPM with $61M.",
     "body": "Gambit (Spark/Kleiner/Cyberstarts) maps infrastructure, tools and backups and continuously validates the full recovery path — its research found only ~5% of enterprise systems are truly ransomware-resilient. Resilience is shifting from backup/DR tooling to a continuous posture measurement.",
     "action": "Run a 30-day resilience assessment on 2-3 critical apps to close the 'we assume we can recover' gap.",
     "tag": "Resilience · High"},
    {"headline": "Agent control-plane consolidates across incumbents and startups.",
     "body": "Akamai launched cross-platform Agent Security (GA Q1 2027); Cisco/Splunk bought in the prior cycle; and startups split into four distinct sub-approaches — deterministic enforcement (Sphex), reversible execution (Shepherd), discovery/inventory (Guard0) and behavioral monitoring (Arrakis). The control-plane is now the most contested enterprise AI-security layer.",
     "action": "Track Akamai's GA roadmap and shortlist a discovery/control-plane vendor; agent inventory is the missing prerequisite.",
     "tag": "Agent control-plane · Med"},
    {"headline": "Benchmarks arrive — MLCommons finds 29.2% of agent tasks yield the attacker's goal.",
     "body": "MLCommons Agentic Security 1.0 is the first standardised agentic-AI security benchmark; baseline across 13 frontier models shows 29.2% of agent runs completed both the user task and the forbidden action. This turns agent security from anecdote into a measurable procurement gate.",
     "action": "Make Agentic Security 1.0 scores a procurement requirement for any agentic AI vendor you evaluate.",
     "tag": "Benchmarks · Med"},
    {"headline": "Sovereign AI defense globalises — Sablefell (London) and DELTIC (Beijing).",
     "body": "Sablefell raised $7M (Balderton) to build per-organization custom defensive models for European sovereign cyber independence, while DELTIC launched a sovereign AI gateway for Chinese regulated enterprises. National-security framing of AI defense now spans the UK, EU and China.",
     "action": "Flag Sablefell for quarterly review; anticipate EU AI Act-driven sovereign-security demand in 2027.",
     "tag": "Sovereign AI defense · Med"},
]

m["topRecommendations"] = [
    {"name": "Irregular", "role": "Frontier AI security lab (T1, $1.5B)",
     "action": "Connect with", "domain": "AI Governance / CISO Office", "priority": "High",
     "body": "The best-funded independent source on what frontier models can actually do to enterprise systems — their Feb→June 2026 capability-jump data (0% to reliable at ~$20) is the single most important input to 2027 AI-risk planning.",
     "question": "What specific capabilities should enterprises prepare for in H1 2027 that most security teams are not yet ready for?"},
    {"name": "Gambit Security", "role": "Cyber Resilience Posture Management (T1, $61M)",
     "action": "Adopt / Pilot", "domain": "IT Ops / Business Continuity", "priority": "High",
     "body": "Turns recovery from an assumption into a measurable posture, with only ~5% of systems truly ransomware-resilient. A 30-day resilience pilot on 2-3 critical applications delivers immediate, quantified value.",
     "question": "How does your platform validate multi-cloud recovery where backup tools and processes differ across AWS, Azure and GCP?"},
    {"name": "Akamai Agent Security", "role": "Cross-platform agent governance (T2, incumbent)",
     "action": "Connect with", "domain": "AI Governance / Platform Engineering", "priority": "Med",
     "body": "Unified governance across Bedrock/Vertex/Foundry/Salesforce plus employee-built agents, with a shared agent-intelligence layer and zero agent-side install — the most immediately actionable incumbent option for agent inventory + policy.",
     "question": "How does the shared intelligence layer resolve conflicts when an agent is discovered by both Agent Security and Workforce Protector?"},
]

m["clusterLeaders"] = [
    ["Control-plane", "Akto", "Lyzr OpenController; Tenet; Fiddler AI; Sysdig AI Defense; Bay; WhiteMatter; AIR Security; Cisco Project Quarry; BeyondTrust AI Agent Security; Mitiga AI Agent Security; NVIDIA OpenShell; Dante Security; Polygraf AI; Crux Labs; Stacktrace; Formal; Mint Security; Kora Security; Crimson Ray (Cisco/Splunk); Sphex ▲; Shepherd ▲; Akamai Agent Security ▲"],
    ["SOC", "TENEX.AI", "Mave; Mate Security; Dropzone; Securonix ABA; Artemis Security; Daylight Security; Asymmetric Security; Cydelphi; BlinkOps (BlinkOS); BreachRx Rex Platform; Rival Security; Cotool; CYREBRO AI"],
    ["IAM", "Oak", "Oasis Security; Okta Auth0 AI; Reco; IDENTOS PolicyArc; Clutch Security; Infisical; Beltic; Saviynt Zuma; Mintive; Twine Security; aiQ; GrayPass; Imper.ai; Kong Token Vault; Ory Agent Security; HODOR ▲"],
    ["Endpoint", "Deep Instinct", "Permira; Bloom; Traceforce; Swif.ai; CrowdStrike Falcon AI SOC"],
    ["Offensive", "Method Security", "Novee; XBOW; Ethiack; Ridge Security; WorqAI; VulnCheck; Cobalt RD; Hiveforce; GTscout; Tenzai ▲; Cycode ▲; Irregular ▲; Google Gemini Titanium ▲"],
    ["AppSec/MCP", "Protect AI", "Akto Scan; Safeguard; MetaSecure; StackZero; Apollo Research; KEY MASTER; Mintlify Mintlify; ProofLayer ▲"],
    ["Email/Social", "Abnormal Security", "Sublime Security; Material Security; Tessian; Mimecast AI; Archfer; Valve; Avera AI"],
    ["GRC", "SafeBase", "Trustero; Vanta AI; Drata; Thoropass; Plexus; Credo AI; Polariscope; Camelot; KonaSense; PromptArmor ▲; Strike Graph ▲"],
    ["DLP", "Lasso Security", "Nightfall AI; Mireskill; Imprint (TryHackMe); Cyberhaven; EchoMark; Cylera AI"],
    ["Visibility", "Observe", "Vectorize; Cribl; DataBee; ElastiFlow; Revealix; Osavul; Flashpoint AI; Sekoia"],
    ["Cloud", "Wiz AI Security", "Palo Alto Prisma Cloud AI; Upwind; Sweet Security; Copperhelm; Applied Compute (PANW); Ribon; Dreeze; Gambit Security ▲"],
    ["Services", "Accenture Cyber.ai", "Deloitte; PwC; EY; KPMG; Wipro AI360"],
    ["Emerging", "DataTribe", "Dream; MLCommons Agentic Security 1.0 ▲; Sablefell ▲"],
    ["ASPM", "Kuno", "Zenity; Noma; Apiiro; Prompt Security; Mirascope"],
]

m["movements"] = {
    "newCount": len(NEW),
    "grewFrom": 498,
    "grewTo": m["orgCount"],
    "newClusters": "None — all 25 new orgs land in existing clusters (A/B/C/E/F/H/K/M).",
    "acquisition": "No new acquisitions this cycle. (Palo Alto Networks' Clutch Security acquisition and Runlayer's $90M at $850M were earlier in the month.)",
    "tierHighlights": "New T1 leaders: Irregular ($1.5B frontier lab), Google Gemini Titanium (frontier model), Gambit Security ($61M CRPM, Spark/KP/Cyberstarts). New strong T2s: Tenzai ($75M autonomous pentesting), Cycode (Gartner MQ), Akamai Agent Security (incumbent).",
    "t3Flags": "T3 / marketing-only: Penti, Sattrix NewEvol 2.0, VERIMORPH (research), DELTIC AI (press-release). Rank low or watch-only.",
    "context": "Biggest week of 2026 for the horizon: a frontier-security unicorn (Irregular), a frontier cyber model (Gemini Titanium), a category-defining resilience raise (Gambit), an incumbent agent-governance launch (Akamai) and the first agentic-security benchmark (MLCommons) all landed within seven days.",
}

m["geo"] = ("This cycle spans every major tech hub plus several new ones: Tel Aviv (Irregular, Gambit, Arrakis, Cycode, Tenzai) and the SF Bay Area (Tenzai, Perplexity, ProofLayer, Guard0, PromptArmor) lead as the densest axes; Cambridge UK (Sphex) and London (OverMind, Sablefell) anchor a strong UK/European sovereign-security wave that also includes Paris (HODOR), Tübingen (Exponential Security Labs) and Stanford/MIT (Shepherd). The US adds Cambridge MA (Akamai), Mountain View (Gemini Titanium), Wakefield (MLCommons), Seattle (Strike Graph), Atlanta (AiSOC), Boca Raton (Penti) and Hanover NH (TigerByte). Beijing (DELTIC AI) and Ahmedabad (Sattrix) extend the map into China and India — sovereign AI gateway and data-residency SOC respectively. Compared to last cycle's US-shift, this week is defined by sovereign-defense (London/Paris/Beijing) and frontier-lab (Tel Aviv/SF) geography.")

json.dump(d, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("WROTE", OUT)
print("orgCount =", m["orgCount"], "| newCount =", m["newCount"], "| clusters =", m["clusterCount"])
