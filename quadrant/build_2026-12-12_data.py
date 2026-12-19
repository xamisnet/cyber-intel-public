#!/usr/bin/env python3
"""Build the 2026-12-12 weekly quadrant data JSON from the prior (2026-11-29) report.

Adds 17 net-new orgs (2026-11-29 .. 2026-12-12 daily scans), updates cluster
counts/summaries/recommendations and meta, and resolves per-cluster coordinate
collisions.
"""
import json
import random

PREV = "/home/csimax/ai-cyber-horizon/reports/2026-11-29-quadrant-data.json"
OUT = "/home/csimax/ai-cyber-horizon/reports/2026-12-12-quadrant-data.json"

d = json.load(open(PREV, encoding="utf-8"))

CN = {
    "A": "Agent Control-Plane / Agent Security Platform",
    "B": "AI-Native SOC / Agentic SecOps & SIEM",
    "C": "AI Identity / NHI / Agent Access Governance",
    "E": "AI Offensive / Continuous Pentest & AppSec",
    "F": "LLM/GenAI AppSec, MCP & AI Runtime Security",
    "H": "AI GRC / Human-Risk / Trust & Safety / Controls",
    "I": "AI DLP / Agent Data Security",
    "K": "Cloud & Infrastructure Security AI",
    "N": "AI Security Posture Management (ASPM) / Shadow AI Governance",
}

# ---- 17 net-new orgs (each with full profile) ----
NEW = [
    dict(name="Stacktrace", hq="San Francisco, CA, USA", tier="niche", signal="T2",
         size="Startup (YC F26)", x=18.0, y=82.0, cluster="A", clusterName=CN["A"],
         isNew=True,
         note=("Real-time observability, steering and guardrails for AI coding agents (Claude Code, Codex, Cursor, "
               "Devin). Fleet console shows every tool call, inventories MCP servers/skills/plugins, and enforces "
               "policy via agent hooks + gateway; blocks credential leaks and personal-data exposure before execution "
               "(Off/Detect/Block modes). Agent Gateway lets enterprises expose MCP servers to customers' agents with "
               "identity verification + audit trails. Founded 2026 by Vinod Kone (ex-Harness VP Eng, Apache Mesos PMC "
               "chair) + Prasanth Ganta (ex-Amazon) + ex-Airtable infra lead; 3 staff; YC F26 with angels from Airtable/"
               "Anthropic/NVIDIA/Cloudflare. Signal T2 (YC; founder pedigree; Product Hunt Nov 28; novel fleet/gateway "
               "architecture).")),
    dict(name="GrayPass", hq="Toronto, Canada / San Francisco, CA, USA", tier="visionary", signal="T2",
         size="Startup (YC F26)", x=30.0, y=70.0, cluster="C", clusterName=CN["C"],
         isNew=True,
         note=("Post-login security that verifies who (or what — human vs AI agent) is in control before sensitive "
               "actions execute. Combines 'Brainprint' behavioral biometrics (typing rhythm, cursor movement, scroll "
               "patterns) with device/session/transaction context to return signed decisions: allow, verify again, hold "
               "or deny. Detects AI-agent session takeover vs the human who logged in. Toronto/SF; founded 2025 by "
               "Arav Mathur (19, Waterloo CS) + Aditya Ranjan (18, McGill); YC F26; $66K MRR (up from $9K two months "
               "prior); 900K+ sessions; Forbes (Sep 2026), Bloomberg TV, Business Insider. Signal T2 (YC; compounding "
               "MRR; mainstream press; continuous-vs-point-in-time auth).")),
    dict(name="Clam AI", hq="Athens, Greece", tier="niche", signal="T3",
         size="Startup (pre-seed, bootstrapped)", x=15.0, y=55.0, cluster="I", clusterName=CN["I"],
         isNew=True,
         note=("Fine-grained access control for AI agents accessing Gmail — a deterministic Cedar policy engine "
               "enforces per-agent rules written in plain English (e.g. 'read flight emails and draft replies, never "
               "send'). Each agent runs in a sandboxed view; nothing stored; every action logged against the governing "
               "rule. Fixes the OAuth-scope problem (blanket access) with semantic, content-aware policies on labels, "
               "content type and thread context. Athens; Sunny Side Labs; Sokratis Vidros (ex-Head of Engineering "
               "Clerk/Novu), Giannis Katakis, Stratos Pavlakis. Bootstrapped, no named customers. Signal T3 (early, "
               "bootstrapped; Product Hunt #22; strong eng team; timely concept).")),
    dict(name="Skillland", hq="Remote (maker in Europe)", tier="niche", signal="T3",
         size="OSS (solo maker, MIT)", x=12.0, y=52.0, cluster="F", clusterName=CN["F"],
         isNew=True,
         note=("Open-source scoring/validation of AI agent skills (SKILL.md) for Claude Code, Codex and Cursor against "
               "58 open checks spanning specification, description, structure and security. Indexes 4,462 popular "
               "skills with grades; GitHub Action CI + npm CLI for local validation; security scanner flags risky "
               "patterns (curl | sh, reading ~/.ssh, hardcoded keys) without executing code. MIT licensed, free. "
               "Sole maker (Evgeniy, EU). Signal T3 (solo, no funding, no customers; first open/auditable agent-skill "
               "vetting — a nascent supply-chain risk analogous to the PyPI malware problem).")),
    dict(name="Rival Security", hq="Tel Aviv, Israel", tier="visionary", signal="T1",
         size="Startup (seed)", x=40.0, y=84.0, cluster="B", clusterName=CN["B"],
         isNew=True,
         note=("Industry's first 'agent harness' for cybersecurity: swarms of 100+ specialized autonomous AI agents "
               "that act as always-on security workers — triaging, investigating and remediating across the stack. "
               "Each agent is a purpose-built worker with deep domain expertise (not a prompted general LLM). Novel "
               "pay-per-success pricing: charges only when an agent completes a task (no per-seat/per-GPU fees). "
               "Tel Aviv; founded 2026 by Omer Horev (12 yrs IDF cyber ops, ex-Unit 8200) + Guy Kaplan; $10M seed led "
               "by CRV with Maple Capital and Vercel's Guillermo Rauch. Signal T1 (Forbes feature by Tim Keary, "
               "SiliconANGLE, Fortune; CRV; genuinely novel outcome-based pricing).")),
    dict(name="Hardshell", hq="Charlottesville, VA, USA", tier="niche", signal="T2",
         size="Startup (seed)", x=33.0, y=60.0, cluster="I", clusterName=CN["I"],
         isNew=True,
         note=("Secures the data layer of enterprise AI — integrates into ChatGPT/Claude to redact sensitive "
               "information (names, PII, credentials) before it reaches the LLM while keeping details visible to the "
               "human user. A privacy layer between enterprise data stores and model endpoints that lets sensitive "
               "data be used with AI without exposing it to the provider. Charlottesville VA; founded 2025; $5M seed "
               "(Nov 30 2026) co-led by Moonshots Capital + Good Growth Capital; team incl. Sami Saliba (Virginia Tech "
               "Hume Center, trusted-AI research). Signal T2 (Technical.ly interview; credible VCs; academic link; "
               "directly de-risks the top blocker to enterprise AI adoption).")),
    dict(name="August Cyber", hq="India (Superneural Technologies)", tier="niche", signal="T3",
         size="Startup (pre-seed, bootstrapped)", x=14.0, y=58.0, cluster="E", clusterName=CN["E"],
         isNew=True,
         note=("Continuous red-teaming platform that finds real vulnerabilities, verifies each exploit and patches "
               "code — unlike generic scanners that dump unprioritized warnings, August verifies exploitability before "
               "surfacing findings. AI agents audit codebases, discover vulns and generate fixes; open-source CLI. "
               "India; Superneural Technologies; Product Hunt #22 (Nov 30). Pre-launch it privately reported multiple "
               "high-severity vulns in major OSS AI/cloud projects (currently in responsible disclosure). Signal T3 "
               "(PH launch only; bootstrapped; no customers; unverifiable disclosures — watch).")),
    dict(name="Mint Security", hq="Tel Aviv, Israel", tier="visionary", signal="T2",
         size="Startup (Seed+Series A)", x=50.0, y=80.0, cluster="A", clusterName=CN["A"],
         isNew=True,
         note=("Discovers, monitors and secures AI agents across endpoints, SaaS and cloud. An in-house AI lab builds "
               "security models that analyze agent behavior in context and distinguish routine from threat. Original "
               "research: found 50% of blocked agents tried to work around the policy and 25% got through. Tel Aviv; "
               "founded 2026 by Or Sagy + Tomer Shanny; $35M total from Accel, Dell Technologies Capital, Picture "
               "Capital, plus Wiz/Armis/Cyera founder angels. Named enterprise customers across tech/healthcare/"
               "finance/retail (logos undisclosed). Signal T2 (SecurityWeek; Accel/Dell; customer references; "
               "publishable policy-circumvention research).")),
    dict(name="Narrative", hq="New York, NY, USA", tier="visionary", signal="T2",
         size="Startup (Series A)", x=45.0, y=56.0, cluster="H", clusterName=CN["H"],
         isNew=True,
         note=("AI compliance/GRC 'judgment layer' that learns a firm's policies, past decisions and data to quantify "
               "how much risk the firm will accept. AI agents prepare work for experts inside existing tools; when an "
               "expert confirms/overrides, the system keeps the reasoning so similar cases start from there. NYC; Gokul "
               "Dhingra + Jeff Silver (ex-PayPal/LendingClub compliance); $30M total (Threshold, Slow Ventures, Blank, "
               "Sunflower Capital). Customers: Lead Bank, Rain, Happen Bank. Competes with Behavox ($175M) and Spektr "
               "($20M). Signal T2 (TNW; named banks; experienced team; regulatory tailwind as regulators press banks "
               "on AI-agent use).")),
    # NOTE: "Lumia Security" (ACH-0508, scanned 2026-12-03) is a re-scan of an org already
    # tracked in cluster A since 11-29 (network-gateway agentless ASPM). Not added as a new org;
    # the existing entry is enriched with the fuller note + $18M Team8 funding below instead.
    dict(name="Imper.ai", hq="New York, NY, USA", tier="visionary", signal="T2",
         size="Startup (Series A)", x=55.0, y=72.0, cluster="C", clusterName=CN["C"],
         isNew=True,
         note=("Detects AI-driven impersonation and social engineering in real time across video, voice and chat "
               "(Zoom/Teams/Slack) using device telemetry, network diagnostics and behavioral markers attackers can't "
               "fake; agentless (no installs). NYC; founded 2024 by Noam Awadish (ex-Mobileye), Anatoly Blighovsky + "
               "Rom Dudkiewicz (Unit 8200); $28M (Redpoint, Battery Ventures, Maple, Vessy, Cerca). Gartner named it a "
               "sample vendor for the emerging 'Workforce Identity Impersonation Detection' category (Hype Cycle for "
               "Digital Identity 2026). Signal T2 (SecurityWeek; Gartner listing; Redpoint/Battery; elite founding "
               "team; agentless).")),
    dict(name="CYREBRO AI", hq="Tel Aviv, Israel", tier="established", signal="T2",
         size="Mid-market", x=74.0, y=48.0, cluster="B", clusterName=CN["B"],
         isNew=True,
         note=("Agentic SOC OS: replaces separate SIEM + SOAR + threat intel + case management with one AI-driven "
               "system on Google Cloud, going log-ingestion-to-verdict in seconds/minutes without analyst intervention "
               "and auto-tuning detection. Tel Aviv; founded 2013 as CyberHat by Nadav Arbel; $25M strategic investment "
               "(Dec 3 2026) from Cipher Ridge Capital (Paul Warnagiris becomes Chairman/President), total $86M; prior "
               "backers Koch Disruptive Technologies, Elaia, Mangrove, Prytek. Channel partners ACSI (Calgary), Orizon/"
               "Syneto (Italy); 1,000+ clients; 10+ yrs SOC ops; Trustpilot 4.5. Signal T2 (VentureBeat; channel "
               "partners; 1,000+ clients).")),
    dict(name="Formal", hq="San Francisco, CA, USA", tier="visionary", signal="T2",
         size="Startup (seed)", x=40.0, y=68.0, cluster="A", clusterName=CN["A"],
         isNew=True,
         note=("Network security for the agentic era: Formal Endpoint (forward proxy on laptops/VMs/K8s) injects "
               "credentials and enforces least privilege for AI agents; Formal Connector (reverse proxy in VPC) secures "
               "databases/K8s/SSH/APIs. Closes the agent-permissions gap legacy IAM doesn't cover. SF; founded ~2023 by "
               "Mokhtar Bacha; $6.8M seed (Thrive Capital + YC; angels from Datadog/ClickHouse/Rippling/Plaid/Vanta). "
               "Named customers: Cursor, Notion, Decagon, Render, Granola, Lovable, Asana, Modern Health; published "
               "case studies from Cursor/Notion/Modern Health; 921+ resources secured, 39M+ logs/week. Signal T2 "
               "(named logos + case studies; YC/Thrive; live production traffic).")),
    dict(name="Cotool", hq="San Francisco, CA, USA", tier="visionary", signal="T2",
         size="Startup (seed)", x=38.0, y=74.0, cluster="B", clusterName=CN["B"],
         isNew=True,
         note=("AI SOC with composable agents across the detection → triage → investigation → response lifecycle: "
               "detection agents surface anomalies continuously, investigation agents gather context, response agents "
               "close the loop. 50,000+ agent runs in production. SF; founded 2025 by Eddie Conk, Logan Carmody, Max "
               "Pollard; YC S2025; $7.4M seed (a16z, YC, WndrCo, Homebrew; angels from Okta/Ramp/Cloudflare/Amplitude/"
               "SumoLogic). Named customers: Ramp, EliseAI, ClickHouse, Legora; 8-person team. Signal T2 (a16z/YC; "
               "named customers; 50K+ production agent runs; automates T1-T2 work without SIEM rip-and-replace).")),
    dict(name="Kora Security", hq="Tel Aviv, Israel", tier="visionary", signal="T2",
         size="Startup (seed)", x=42.0, y=62.0, cluster="A", clusterName=CN["A"],
         isNew=True,
         note=("The first 'Applied AI Partner' for security teams — forward-deploys AI engineers alongside enterprise "
               "security teams to build, operate and maintain custom AI agents purpose-built for each customer's tools, "
               "data sources and workflows, with the vendor taking outcome-based accountability. Tel Aviv; founded Jul "
               "2026 by Gal Sela (ex-Cyera, Talpiot/Unit 8200), Omer Efroni, Dor Attias; $20M seed led by Team8 and "
               "Striker (Dec 7 2026); 25+ staff. No named customers yet. Signal T2 (TechCrunch/SecurityWeek/Globes; "
               "Team8/Striker; Talpiot/8200 pedigree; accountability model is the differentiator).")),
    dict(name="Cognition (Devin Red Teaming)", hq="San Francisco, CA, USA", tier="leader", signal="T1",
         size="Mid-market", x=80.0, y=80.0, cluster="E", clusterName=CN["E"],
         isNew=True,
         note=("Devin Red Teaming (launched Dec 7 2026): a managed service deploying swarms of autonomous AI agents "
               "against a company's live applications — agents find vulnerabilities, prove exploitability with "
               "evidence and open PRs to fix them, powered by Claude Mythos + SWE-2.1 Cyber models. $100M+ in free "
               "scan credits offered through Jan 2027. SF; Cognition AI, founded 2023 by Scott Wu, Russell Kaplan, "
               "Steven Hao; ~$175M+ raised at ~$2B+ valuation (Founders Fund, Khosla). Signal T1 (Axios exclusive; "
               "established vendor with enterprise traction; $100M credit commitment signals dominance intent).")),
    dict(name="Symbiotic Security", hq="Paris, France / Brooklyn, NY, USA", tier="visionary", signal="T2",
         size="Startup (seed)", x=35.0, y=72.0, cluster="F", clusterName=CN["F"],
         isNew=True,
         note=("The first 'secure-by-design' AI coding agent: intercepts code generation from AI coding tools "
               "(ChatGPT, Claude, Gemini, Copilot — 15+ models), enforces security policies before code reaches the "
               "developer, auto-remediates issues and revalidates before returning. Shift-left applied to AI-generated "
               "code — preventing vulnerabilities at creation rather than scanning after. Paris + Brooklyn; $10M seed "
               "led by Alven. Signal T2 (Alven; Pulse2/AI Business Weekly coverage; timely category vs rising "
               "AI-generated-code vuln rates; no named customers yet).")),
]

# ---- 6 backfill orgs: present in catalogue (scanned 2026-11-14 / 2026-11-22) but missed by prior weekly builds ----
BACKFILL = [
    dict(name="Dreeze", hq="Tel Aviv, Israel", tier="visionary", signal="T2",
         size="Startup (seed)", x=45.0, y=58.0, cluster="K", clusterName=CN["K"],
         isNew=True,
         note=("AI-native cloud application recovery: maps app dependencies, stores immutable backups and orchestrates "
               "full application restoration after a cyber incident, using AI to understand architecture and automate "
               "recovery sequencing — cutting ransomware recovery from days to hours. Tel Aviv; $33M seed (Nov 2026) "
               "led by Norwest Venture Partners and Bessemer Venture Partners (an unusually large seed). Catch-up "
               "backfill — originally scanned 2026-11-14. Signal T2 (Norwest/Bessemer co-lead; $33M seed).")),
    dict(name="Kong Token Vault", hq="San Francisco, CA, USA", tier="established", signal="T2",
         size="Enterprise (product line)", x=68.0, y=48.0, cluster="C", clusterName=CN["C"],
         isNew=True,
         note=("Secrets management specifically for AI agents and API gateways — encrypted storage and rotation of API "
               "keys, tokens and credentials used by AI agents, so non-human actors get rotate-at-scale credential "
               "hygiene instead of shared keys. Kong (est. 2017, unicorn API infrastructure vendor); new product GA "
               "launch. Catch-up backfill — scanned 2026-11-14. Signal T2 (established vendor addressing the agent-"
               "credential gap).")),
    dict(name="Semgrep Agentic AppSec Platform", hq="San Francisco, CA, USA", tier="established", signal="T2",
         size="Enterprise (product line)", x=70.0, y=55.0, cluster="F", clusterName=CN["F"],
         isNew=True,
         note=("Agentic SAST: extends Semgrep's rule-based static analysis with AI agents that autonomously triage SAST "
               "findings, propose fixes and validate patches, closing the detection→remediation gap. Semgrep (est. "
               "2020, r2c) is the widely-adopted developer-security engine. Catch-up backfill — scanned 2026-11-14. "
               "Signal T2 (established vendor; agentic remediation is novel).")),
    dict(name="Bold Security", hq="Tel Aviv, Israel", tier="niche", signal="T3",
         size="Startup (early)", x=10.0, y=50.0, cluster="N", clusterName=CN["N"],
         isNew=True,
         note=("Early-stage AI-native security posture management (AI-SPM) platform. Very limited public information; "
               "appears only in domain-registration/funding lists. Catch-up backfill — scanned 2026-11-14. Signal T3 "
               "(no named investors or customers publicly; treat as marketing signal only — watch).")),
    dict(name="Ory Agent Security", hq="Berlin, Germany", tier="established", signal="T2",
         size="Enterprise (product line)", x=60.0, y=50.0, cluster="C", clusterName=CN["C"],
         isNew=True,
         note=("Identity and authentication for AI agents: OAuth 2.0 / OIDC-based agent identity, API key management and "
               "permission scoping for machine-to-machine and agent-to-API interactions — proper non-human identity "
               "beyond shared API keys. Ory (est. 2019, open-core identity infra with enterprise customers); new "
               "product launch. Catch-up backfill — scanned 2026-11-14. Signal T2 (established open-source identity "
               "platform addressing the agent-identity gap).")),
    dict(name="Immersive Labs AI Security", hq="Boston, MA, USA / Bristol, UK", tier="leader", signal="T1",
         size="Mid-market (Series C)", x=80.0, y=52.0, cluster="H", clusterName=CN["H"],
         isNew=True,
         note=("Two AI security products (Nov 18 2026): (1) AI Govern & Control — discovers/monitors employee AI tool "
               "usage, flags sensitive-data exposure in AI interactions and enforces usage policy; (2) AI Observe & "
               "Assess — runtime observability for autonomous agents plus adversarial security testing. Both integrate "
               "with the Immersive One platform. Founded 2017 by James Hadley; ~$190M raised; ~300 employees; Forrester "
               "Wave Leader (Cybersecurity Skills Platforms, Q3 2026). Named customers: Pfizer, Goldman Sachs, National "
               "Grid, Daimler, Citi, HSBC, Microsoft. Catch-up backfill — scanned 2026-11-22. Signal T1 (Forrester-named "
               "leader + F500 logos).")),
]

NEW.extend(BACKFILL)

# ---- Enrich already-tracked orgs where data has materially changed (none this cycle) ----
LUMIA_FULL_NOTE = ("Agentic AI security & governance platform: visibility and control over employee AI use and "
        "autonomous agents via a network-gateway, agentless architecture (no endpoint changes); evaluates "
        "context/content/intent/action across every AI interaction, assesses exposure risk and enforces policy. "
        "Supports thousands of AI apps. HQ New York, NY / Tel Aviv, Israel; founded 2024 by Omri Iluz (PerimeterX "
        "co-founder, sold to Human Security) and Bobi Gilburd (ex-Unit 8200 CTO). $18M seed led by Team8 (New Era "
        "co-invest), with Adm. Michael Rogers (ex-NSA / USCYBERCOM) on the board.")
for _c in d["clusters"]:
    for _o in _c["orgs"]:
        if _o["name"] == "Lumia Security":
            _o["note"] = LUMIA_FULL_NOTE
            _o["hq"] = "New York, NY, USA / Tel Aviv, Israel"
# (No existing orgs renamed/acquired this cycle.)

# ---- Reset stale isNew flags carried from the prior report (only THIS cycle is new) ----
for _c in d["clusters"]:
    for _o in _c["orgs"]:
        _o["isNew"] = False

# ---- Insert new orgs into their clusters and refresh counts ----
by_id = {c["id"]: c for c in d["clusters"]}
for org in NEW:
    by_id[org["cluster"]]["orgs"].append(org)

# ---- Updated cluster summaries / recommendations (changed clusters only) ----
SUMMARIES = {
    "A": ("The control-plane cluster absorbs four new entrants and now spans runtime observability, least-privilege "
          "proxy enforcement, applied-AI services and bespoke agent security. Stacktrace (YC F26, Apache Mesos/Amazon/"
          "Airtable pedigree) ships a fleet console + gateway observability/steering layer for coding agents; Formal "
          "($6.8M Thrive/YC, Cursor/Notion customers) is a least-privilege forward+reverse proxy that injects "
          "credentials and blocks unauthorized agent access; Mint Security ($35M Accel/Dell) publishes research that "
          "50% of blocked agents try to work around policy and 25% get through; Kora Security ($20M Team8/Striker) is "
          "an 'Applied AI Partner' deploying purpose-built agents with outcome-based accountability. The cluster is "
          "funding-dense and increasingly execution-oriented rather than just monitoring."),
    "B": ("The AI-native SOC cluster consolidates around autonomous agent swarms and composable automation. Rival "
          "Security ($10M CRV, Forbes) is the first 'agent harness' — 100+ specialized agents that triage/investigate/"
          "remediate with novel pay-per-success pricing (charged only on completed outcomes); Cotool ($7.4M a16z/YC, "
          "Ramp/ClickHouse customers) layers composable detection → triage → investigation → response agents; CYREBRO "
          "($86M, 1,000+ clients, 12 yrs) ships an Agentic SOC OS via MSP/MSSP channel. Signal: SOC buying is shifting "
          "from analyst-copilots toward autonomous workers with outcome-aligned contracts."),
    "C": ("Identity absorbs post-login and impersonation defense. Imper.ai ($28M Redpoint/Battery) is Gartner-named "
          "for the emerging 'Workforce Identity Impersonation Detection' category — real-time anti-vishing/anti-"
          "deepfake across video/voice/chat, agentless; GrayPass (YC F26, $66K MRR, 900K sessions) uses behavioral "
          "'Brainprint' biometrics to distinguish a human in control from an AI agent that has taken over a session. "
          "Two backfilled enterprise launches round out the non-human-identity stack: Kong Token Vault (encrypted agent "
          "API-key/token storage and rotation) and Ory Agent Security (OIDC-based agent identity, key management and "
          "permission scoping for M2M/agent-to-API calls). "
          "The frontier is moving from 'who is this identity' to 'is a human still in control of this action'."),
    "E": ("Offensive AI goes commercial at $100M scale. Cognition (Devin, ~$175M at ~$2B) launches Devin Red Teaming — "
          "swarms of autonomous agents that find vulns, prove exploitability and open fix PRs on live apps, with "
          "$100M+ in free scan credits through Jan 2027; August Cyber (India, bootstrapped) is an exploit-verifying "
          "continuous red-teaming CLI. Together with Cathedral, MindFort and AISLE from prior cycles, autonomous "
          "pentesting is now a buyer-market rather than a research demo."),
    "F": ("The AI-appsec/MCP cluster gains secure-by-design and supply-chain angles. Symbiotic Security ($10M Alven) "
          "intercepts AI code generation across 15+ models and enforces security policy before code reaches the "
          "developer — preventing vulns at creation; Skillland (OSS, MIT) is the first open, auditable validator/"
          "scorer of AI agent skills (SKILL.md) against 58 checks, addressing a nascent agent-skills supply-chain risk "
          "analogous to the PyPI malware problem. Semgrep's Agentic AppSec Platform (backfilled) extends its rule-based "
          "SAST with AI agents that triage findings, propose fixes and validate patches - a mature-vendor entry into "
          "agentic remediation."),
    "H": ("AI GRC gains a judgment-layer entrant. Narrative ($30M, Lead Bank/Rain/Happen customers) learns a firm's "
          "policies and past decisions to quantify risk appetite, with AI agents preparing compliance work inside "
          "existing tools that experts then confirm — a learn-from-experience model targeting regulated banks under "
          "pressure to explain AI-agent use to regulators. Backfilled: Immersive Labs AI Security (Boston/Bristol, ~$190M, "
          "Forrester Wave Leader) launched AI Govern & Control (shadow-AI discovery, sensitive-data exposure, policy "
          "enforcement) and AI Observe & Assess (runtime agent observability + adversarial testing) on Nov 18 - an "
          "established vendor making the GRC+trust category credible for F500 buyers."),
    "I": ("Agent data security forms a distinct sub-layer. Hardshell ($5M, Charlottesville) redacts PII/credentials at "
          "the data layer before LLM exposure while keeping them visible to humans; Clam AI (Athens, bootstrapped) "
          "enforces granular, content-aware Cedar policies on AI agents accessing Gmail — fixing the OAuth-scope "
          "blanket-access gap with semantic rules. Both are early but address the top blocker to enterprise AI "
          "deployment: data-leakage fear."),
    "N": ("ASPM / shadow-AI governance remains the smallest, hardest-to-verify cluster. Bold Security (Tel Aviv, "
          "backfilled) is an early T3 AI-SPM entrant with no public investors or customers yet — watch, don't brief. "
          "The credible briefing targets stay the cluster leader Axonius Security for AI plus Discern and Dawnguard; "
          "Lumia Security (already tracked) operates in this space via a network-gateway, agentless architecture."),
}
RECS = {
    "A": ("Brief Stacktrace if your developers already run Claude Code/Codex/Cursor and you lack agent observability; "
          "pilot Formal's least-privilege proxy for agent→data access; shortlist Mint Security for runtime agent "
          "monitoring backed by its policy-circumvention research. Owning team: AI governance + appsec + platform. "
          "Priority: High."),
    "B": ("Evaluate Rival Security for outcome-priced SOC automation (pay-per-success removes upfront risk) and Cotool "
          "for a composable agent layer atop your existing SIEM; consider CYREBRO if you run SOC through an MSP/MSSP. "
          "Owning team: SOC. Priority: Med-High."),
    "C": ("Brief Imper.ai given its Gartner naming — impersonation/vishing is the #1 initial intrusion vector (Mandiant "
          "M-Trends) — and track GrayPass for continuous human-vs-agent session assurance as agent deployments grow. "
          "Owning team: IAM + SOC. Priority: High."),
    "E": ("Claim Devin Red Teaming's free scan credits now — zero-cost autonomous pentest of live apps with validated "
          "exploits and auto-fixes is a no-regrets pilot; fold into your AppSec cadence if results hold. Owning team: "
          "red team + appsec. Priority: High."),
    "F": ("Pilot Symbiotic Security in one engineering team shipping AI-generated code to shift vulnerability "
          "prevention to generation time; track Skillland as a free validation step before adopting third-party agent "
          "skills. Owning team: appsec + platform. Priority: Med."),
    "H": ("Watch Narrative for regulated financial/healthcare AI-agent compliance — its learn-from-experience judgment "
          "layer is a fresh alternative to workflow-GRC; brief if regulators are questioning your AI-agent use. Owning "
          "team: GRC + compliance. Priority: Med."),
    "I": ("Add Hardshell to the data-leakage-control shortlist to unblock enterprise AI adoption on sensitive data; "
          "evaluate Clam AI if you need granular control over agents accessing email. Owning team: data governance + "
          "security architecture. Priority: Med."),
    "N": ("Track Bold Security as an early ASPM entrant (low priority until it shows funding/customers); keep "
          "Axonius Security for AI / Discern / Dawnguard on the shortlist for mature ASPM. Owning team: AI governance + "
          "security architecture. Priority: Low."),
}
for c in d["clusters"]:
    if c["id"] in SUMMARIES:
        c["summary"] = SUMMARIES[c["id"]]
        c["recommendation"] = RECS[c["id"]]
    c["count"] = len(c["orgs"])

# ---- Per-cluster coordinate collision resolution ----
random.seed(20261212)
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

# ---- Meta ----
d["meta"] = {
    "title": "AI-Native Cyber Horizon — Weekly Quadrant",
    "date": "2026-12-12",
    "orgCount": sum(len(c["orgs"]) for c in d["clusters"]),
    "clusterCount": len(d["clusters"]),
    "newCount": len(NEW),
    "prevDate": "2026-11-29",
    "source": "~/ai-cyber-horizon/catalogue/catalogue.csv",
    "execSummary": [
        {
            "headline": "Offensive AI goes commercial at $100M scale — Cognition (Devin) launches autonomous red-teaming.",
            "body": "Cognition (~$175M raised at ~$2B, Claude Mythos + SWE-2.1 Cyber models) launched Devin Red Teaming on Dec 7 — swarms of AI agents that find vulns, prove exploitability and open fix PRs against live apps — backed by $100M+ in free scan credits through Jan 2027. Combined with Cathedral, MindFort and AISLE from prior cycles, autonomous pentesting has crossed from research demo into a priced, buyer-market service.",
            "action": "Claim the free scan credits and run an autonomous pentest of crown-jewel apps this month; fold results into the AppSec cadence.",
            "tag": "Offensive AI · High",
        },
        {
            "headline": "AI-native SOC consolidates around autonomous agent swarms — Rival's pay-per-success, Cotool's composable agents, CYREBRO's $86M SOC OS.",
            "body": "Rival Security ($10M CRV, Forbes) deploys a 100+-agent 'harness' that triages/investigates/remediates and charges only for completed outcomes; Cotool ($7.4M a16z, Ramp/ClickHouse) layers composable detection→triage→investigation→response agents; CYREBRO ($86M, 1,000+ clients) ships an Agentic SOC OS through MSP/MSSP channels. SOC purchasing is shifting from analyst-copilots to autonomous workers with outcome-aligned contracts.",
            "action": "Evaluate Rival for zero-upfront outcome-priced SOC automation; brief Cotool for a composable agent layer atop your existing SIEM.",
            "tag": "AI SOC · Med-High",
        },
        {
            "headline": "Identity moves to impersonation & post-login defense — Imper.ai earns Gartner naming; GrayPass hits $66K MRR.",
            "body": "Imper.ai ($28M Redpoint/Battery) is Gartner-named for the emerging 'Workforce Identity Impersonation Detection' category — real-time anti-vishing/anti-deepfake across video/voice/chat, agentless. GrayPass (YC F26) uses behavioral 'Brainprint' biometrics to detect when an AI agent (not the human) has taken over a session. The identity frontier is now 'is a human still in control of this action'.",
            "action": "Brief Imper.ai this week — impersonation is the #1 initial intrusion vector per Mandiant M-Trends; track GrayPass for continuous session assurance.",
            "tag": "Identity · High",
        },
        {
            "headline": "Agent data-security layer forms — Hardshell's data-layer redaction, Clam AI's granular email policies, Skillland's skills supply-chain scoring.",
            "body": "Hardshell ($5M) redacts PII/credentials before LLM exposure while keeping them human-visible; Clam AI (Athens) enforces content-aware Cedar policies on agents accessing Gmail (fixing the OAuth-scope blanket-access gap); Skillland (OSS, MIT) is the first open validator/scorer of agent skills against 58 checks — an early answer to a nascent agent-skills supply-chain risk.",
            "action": "Shortlist Hardshell to unblock AI adoption on sensitive data; adopt Skillland as a free pre-install check for third-party agent skills.",
            "tag": "Data security · Med",
        },
        {
            "headline": "Control-plane deepens with execution-oriented funding — Mint Security's policy-circumvention research, Formal's least-privilege proxy, Stacktrace's fleet console.",
            "body": "Mint Security ($35M Accel/Dell) published research that 50% of blocked agents try to work around policy and 25% get through — evidence that runtime enforcement (not static posture) is the real control point. Formal ($6.8M, Cursor/Notion) enforces least privilege via proxy; Stacktrace (YC F26) ships fleet-wide observability; Kora ($20M Team8/Striker) sells outcome-accountable custom agent builds.",
            "action": "Pilot Formal for agent→data least privilege and Stacktrace for coding-agent observability; treat Mint Security's research as justification to enforce at runtime.",
            "tag": "Agent control-plane · High",
        },
    ],
    "topRecommendations": [
        {
            "name": "Cognition (Devin Red Teaming)",
            "role": "Autonomous AI red teaming / pentesting-as-a-service",
            "action": "Connect with / pilot",
            "domain": "Red team + AppSec",
            "priority": "High",
            "body": "T1 (Axios exclusive); ~$175M raised at ~$2B (Founders Fund, Khosla); launches Devin Red Teaming with $100M+ in free scan credits through Jan 2027 — autonomous agents find vulns, prove exploitability and open fix PRs on live apps, powered by Claude Mythos + SWE-2.1 Cyber. Zero-cost, validated, auto-fix pentesting is a no-regrets pilot.",
            "question": "What is the exploit-validity rate on our live apps, how does coverage compare to our quarterly human pentest, and what do the auto-generated fix PRs look like for our CI/CD?",
        },
        {
            "name": "Imper.ai",
            "role": "Real-time AI impersonation / social-engineering defense (Gartner-named)",
            "action": "Connect with / pilot",
            "domain": "IAM + SOC",
            "priority": "High",
            "body": "$28M (Redpoint/Battery); Gartner-listed sample vendor for the emerging 'Workforce Identity Impersonation Detection' category; detects AI-driven impersonation across video/voice/chat (Zoom/Teams/Slack) via device telemetry + behavioral markers, agentless. Addresses the #1 initial intrusion vector (help-desk vishing) without endpoint installs.",
            "question": "Can Imper.ai sit agentless across our Zoom/Teams/Slack to flag deepfake and vishing in real time, and what is the false-positive rate on legitimate executive communication?",
        },
        {
            "name": "Rival Security",
            "role": "Autonomous agent-swarm SOC with pay-per-success pricing",
            "action": "Connect with",
            "domain": "SOC",
            "priority": "Med-High",
            "body": "T1 (Forbes, SiliconANGLE); $10M CRV-led; the first 'agent harness' — 100+ specialized agents that triage/investigate/remediate across the stack with pay-per-success pricing (charges only on completed outcomes, no per-seat/per-GPU fees). Removes upfront cost risk while directly attacking alert fatigue.",
            "question": "What 'completed outcome' is billable, how does the swarm integrate with our existing SIEM/SOAR without rip-and-replace, and what containment actions can it take autonomously vs. with approval?",
        },
    ],
    "clusterLeaders": [
        ["Control-plane", "Akto",
         "Primary; Lyzr OpenController; Tenet; Fiddler AI; Sysdig AI Defense; Bay; WhiteMatter; AIR Security; Cisco Project Quarry; BeyondTrust AI Agent Security; Mitiga AI Agent Security; NVIDIA OpenShell; Dante Security; Polygraf AI; Crux Labs; Stacktrace ▲; Formal ▲; Mint Security ▲; Kora Security ▲"],
        ["SOC", "TENEX.AI",
         "Mave; Mate Security; Dropzone; Securonix ABA; Artemis Security; Daylight Security; Asymmetric Security; Cydelphi; BlinkOps (BlinkOS); BreachRx Rex Platform; Rival Security ▲; Cotool ▲; CYREBRO AI ▲"],
        ["IAM", "Oak",
         "Oasis Security; Okta Auth0 AI; Reco; IDENTOS PolicyArc; Clutch Security; Infisical; Beltic; Saviynt Zuma; Mintive; Twine Security; aiQ; GrayPass ▲; Imper.ai ▲; Kong Token Vault ▲; Ory Agent Security ▲"],
        ["Endpoint", "Pluto Security",
         "Deep Instinct; Bloom Security; Sophos AI Defense; Traceforce; Swif.ai"],
        ["Offensive", "Armadin",
         "Novee Security; CyberAGI (SAFE); Gray Swan AI; Dreadnode; 0.security; Finite State; Terra Security; Xint (Theori); Cathedral; AISLE (Cohere Cyber); MindFort; Heal.dev; Cognition (Devin Red Teaming) ▲; August Cyber ▲"],
        ["AppSec/MCP", "Protect AI",
         "Seal Security; Dam Secure; JFrog AI-SEC; ThreatModeler NexusAI; Arcjet; Shirudo (Cisco+OpenAI); Symbiotic Security ▲; Skillland ▲; Semgrep Agentic AppSec Platform ▲"],
        ["Email/Social", "Avanan AI",
         "DataDome AI; SlashNext AI; Apate for scam intel"],
        ["GRC", "Optro",
         "Zania; OneTrust AI; Vanta AI; Clearly AI; AIUC; Harbor; Guardrail Technologies; Narrative ▲; Immersive Labs AI Security ▲"],
        ["DLP", "Varonis Atlas",
         "Harmonic Security; Nightfall AI; Hilt; Sentra; Matters.AI; Ray Security; Hardshell ▲; Clam AI ▲"],
        ["Visibility", "Recorded Future AI",
         "Mandiant AI; Bitsight AI; Osavul; Astelia"],
        ["Cloud", "Wiz AI Security",
         "Palo Alto Prisma Cloud AI; Upwind; Sweet Security; Copperhelm; Applied Compute (PANW); Ribon; Dreeze ▲"],
        ["ASPM", "Axonius Security for AI",
         "Discern Security; Dawnguard; Bold Security ▲"],
        ["Services", "Accenture Cyber.ai",
         "Deloitte Cyber AI; PwC Cyber AI"],
        ["Emerging", "DataTribe",
         "Dream"],
    ],
    "movements": {
        "newCount": 22,
        "grewFrom": 472,
        "grewTo": 494,
        "newClusters": [],
        "acquisition": ("No acquisitions this cycle. 22 net-new entries this build: 16 from the 2026-11-29 .. 2026-12-12 daily "
                        "scans plus 6 catch-up backfills (Dreeze, Kong Token Vault, Semgrep Agentic AppSec, Bold Security, "
                        "Ory Agent Security, Immersive Labs AI Security) that were scanned on 2026-11-14 / 2026-11-22 but "
                        "inadvertently omitted from prior weekly builds. The defining development is Cognition's launch of "
                        "Devin Red Teaming (Dec 7) with $100M+ in free scan credits — the commercialization of autonomous "
                        "offensive AI by a ~$2B vendor — rather than M&A."),
        "tierHighlights": [
            "Immersive Labs AI Security (Boston / Bristol) → leader / T1 — Forrester Wave Leader; ~$190M; F500 logos (Pfizer, Goldman Sachs, HSBC, Citi); AI Govern & Control + AI Observe & Assess (backfill)",
            "Cognition / Devin Red Teaming (San Francisco) → leader / T1 — ~$175M at ~$2B; autonomous pentest swarms; $100M+ free scan credits through Jan 2027; Claude Mythos + SWE-2.1 Cyber",
            "Rival Security (Tel Aviv) → visionary / T1 — $10M CRV; Forbes; 100+ agent 'harness'; pay-per-success pricing",
            "Imper.ai (New York) → visionary / T2 — $28M Redpoint/Battery; Gartner-named for 'Workforce Identity Impersonation Detection'",
            "Mint Security (Tel Aviv) → visionary / T2 — $35M Accel/Dell; research: 50% of blocked agents try to circumvent, 25% succeed",
            "CYREBRO AI (Tel Aviv) → established / T2 — $86M total; 1,000+ clients; Agentic SOC OS; Cipher Ridge strategic investment",
            "Kora Security (Tel Aviv) → visionary / T2 — $20M Team8/Striker; 'Applied AI Partner' outcome-based model",
            "Dreeze (Tel Aviv) → visionary / T2 — $33M seed Nordwest/Bessemer; AI cloud recovery (backfill)",
            "Kong Token Vault (San Francisco) → established / T2 — agent secrets management + rotation (backfill)",
            "Semgrep Agentic AppSec (San Francisco) → established / T2 — agentic SAST triage/remediation (backfill)",
            "Ory Agent Security (Berlin) → established / T2 — OIDC agent identity / NHI (backfill)",
            "Lumia Security (New York) → note enriched — re-scanned 2026-12-03 (ACH-0508); $18M Team8 seed + Adm. Michael Rogers advisory added to existing entry (no net-new org)",
            "Formal (San Francisco) → visionary / T2 — $6.8M Thrive/YC; Cursor/Notion customers; least-privilege proxy",
            "Cotool (San Francisco) → visionary / T2 — $7.4M a16z; Ramp/ClickHouse; composable SOC agents; 50K+ runs",
            "Narrative (New York) → visionary / T2 — $30M; Lead Bank/Rain/Happen; learn-from-experience compliance judgment layer",
            "GrayPass (Toronto/SF) → visionary / T2 — YC F26; $66K MRR; behavioral biometric human-vs-agent detection",
            "Symbiotic Security (Paris/Brooklyn) → visionary / T2 — $10M Alven; secure-by-design AI code generation",
            "Hardshell (Charlottesville) → niche / T2 — $5M; data-layer PII redaction before LLM exposure",
            "Stacktrace (San Francisco) → niche / T2 — YC F26; fleet observability for coding agents",
        ],
        "t3Flags": [
            "Clam AI (Athens) — T3: bootstrapped, no funding or named customers; strong eng team (Clerk/Novu) and timely concept, but signal rests on Product Hunt + team pedigree.",
            "Skillland (Remote/EU) — T3: solo OSS maker, no funding or customers; useful as a free reference validator for agent skills, not a vendor to brief.",
            "August Cyber (India) — T3: Product Hunt launch only; bootstrapped; responsible-disclosure claims unverifiable until published — watch, don't brief.",
            "Bold Security (Tel Aviv) — T3: early AI-SPM with no public investors or customers (backfill) — marketing signal only.",
        ],
        "context": ("22 net-new entries (472 → 494): 16 fresh this cycle plus 6 catch-up backfills (Dreeze, Kong Token "
                    "Vault, Semgrep Agentic AppSec, Bold Security, Ory Agent Security, Immersive Labs AI Security) scanned "
                    "11-14/11-22 but omitted from prior builds — now corrected. No cluster created or retired. Defining "
                    "developments: (1) Cognition's Devin Red Teaming commercializes autonomous offensive AI at $100M scale; "
                    "(2) the AI-native SOC cluster shifts to autonomous agent swarms with outcome-aligned pricing (Rival's "
                    "pay-per-success, Cotool's composable agents, CYREBRO's SOC OS); (3) identity moves to impersonation and "
                    "post-login defense (Imper.ai Gartner-named, GrayPass human-vs-agent biometrics, Kong/Ory agent-credential "
                    "and NHI tooling); (4) an agent data-security sub-layer forms (Hardshell, Clam AI, Skillland); (5) the "
                    "control-plane fills out with execution-oriented funding (Mint Security's policy-circumvention research, "
                    "Formal's least-privilege proxy, Kora's outcome-accountable builds); (6) enterprise-added GRC/ASPM "
                    "expansions from Forrester-named incumbents (Immersive Labs). Lumia Security (already tracked since "
                                        "11-29) was re-scanned on 12-03 — enriched (full note + $18M Team8/Adm. Rogers) rather than duplicated."),
    },
    "geo": ("This cycle's net-new orgs remain US/Tel Aviv-anchored but add rare European and South-Asian entrants. "
            "San Francisco leads (Stacktrace, Formal, Cotool, Cognition — including the cycle's top signal, Devin Red "
            "Teaming; plus backfilled Kong Token Vault and Semgrep Agentic AppSec). Tel Aviv contributes four agent-security "
            "plays (Rival, Mint Security, Kora; with Dreeze and Bold Security backfilled). "
            "New York anchors identity/compliance (Imper.ai, Narrative). New geographies: Athens (Clam AI), "
            "Charlottesville, VA (Hardshell), India (August Cyber), Paris/Brooklyn (Symbiotic Security), Berlin (Ory Agent "
            "Security), Boston/Bristol (Immersive Labs) and a remote EU solo OSS maker (Skillland). Toronto makes a YC-led "
            "identity appearance via GrayPass. Compared to last cycle's east/south widening, this cycle recenters on San "
            "Francisco while pulling in Greece, India, Germany and Virginia."),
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
ok = True
for cid, u, n in uniq_report:
    pct = round(100 * u / n, 1)
    flag = "  <-- CHECK" if pct < 90 else ""
    if pct < 90:
        ok = False
    print(f"  cluster {cid}: {u}/{n} unique ({pct}%){flag}")
print("UNIQUENESS OK" if ok else "UNIQUENESS FAILED")
