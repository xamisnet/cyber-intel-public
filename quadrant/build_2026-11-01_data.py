#!/usr/bin/env python3
"""Build AI-Native Cyber Horizon weekly quadrant data for 2026-11-01.

Base = 2026-10-25 quadrant JSON (395 orgs, all kept). Adds 19 net-new orgs
from the 2026-10-26 .. 2026-10-31 daily scans (one is a backfill: Tracecat,
first seen 2026-09-29 but never added to the quadrant). Adds one NEW cluster
N = AI Security Posture Management (ASPM) / Shadow AI Governance.

Continuous x/y scoring + per-cluster collision resolution (same as prior).
"""
import json, hashlib, re

PREV = "reports/2026-10-25-quadrant-data.json"
OUT = "reports/2026-11-01-quadrant-data.json"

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


# ---- the 19 net-new orgs (2026-10-26 .. 2026-10-31, + Tracecat backfill) ----
NEW = [
    # ---- backfill: Tracecat (first_seen 2026-09-29, missed in prior quadrant) ----
    dict(name="Tracecat", hq="New York, NY, USA",
         tier="visionary", signal="T2", size="Startup", cluster="B",
         fund=0, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Open-source agentic SOAR / AI-native security automation (YC W24). Workflow engine + case management + multi-agent automation as a Tines/Splunk SOAR alternative; Python-to-no-code builder, MITRE mapping. Customers Depop, Neo Financial, Wealthsimple, Saronic. OSS TracecatHQ/tracecat; HN 264 pts on SHOW HN."),
    # ---- Oct 26 (2) ----
    dict(name="Opsin", hq="San Jose, CA, USA",
         tier="visionary", signal="T2", size="Startup", cluster="C",
         fund=21, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI governance/security platform for enterprise agents: Risk Graph maps agent intent, identity, data access and behavior to detect deviations; runtime containment for Copilot/Claude Enterprise/ChatGPT Enterprise/Gemini. $21M (SYN Ventures + Race Capital). 15+ logos: Baptist Health, UiPath, Culligan, Edmonton Airport."),
    dict(name="Harbor", hq="San Francisco, CA, USA",
         tier="niche", signal="T2", size="Startup", cluster="H",
         fund=10, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="AI agent risk + insurance: identifies agents, measures operational/security/regulatory risk, blocks policy-violating decisions, and insures residual risk (hallucination, data leakage, IP infringement). $10M seed (Base10, 8VC, NFX, Abstract). First customers US/EU/LatAm banks + insurers. Stanford-grad founders."),
    # ---- Oct 27 (3) ----
    dict(name="A Security", hq="New York, NY, USA",
         tier="visionary", signal="T2", size="Startup", cluster="E",
         fund=37, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Autonomous offensive security: continuously identifies cross-domain attack paths (web, AI app, API, network), validates exploitability, remediates via compensating controls. $37M Series A (Lightspeed + Cyberstarts). Founded Jan 2025 by ex-Sygnia Yossi Torati. 30 employees."),
    dict(name="Axonius Security for AI", hq="New York, NY, USA",
         tier="established", signal="T2", size="Enterprise", cluster="N",
         fund=0, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=True,
         note="Axonius ($200M+ raised CPE leader) adds Security for AI: makes AI a first-class asset. Shadow AI Discovery (GA) classifies AI-native/enhanced/infrastructure; AI Platforms Inventory + AI Application Settings (preview Jan 2027). Uses IDP/browser/SaaS telemetry — no new agents."),
    dict(name="Discern Security", hq="Sunnyvale, CA, USA",
         tier="visionary", signal="T2", size="Startup", cluster="N",
         fund=13, named=False, analyst=False, cert=True, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI-native agentic security posture platform ('Discern Security Loop'): six AI agents — Scout/Atlas/Oracle/Pathfinder/Resolve/Mesh — for posture checks, dashboarding, anomaly detection, prioritization, remediation and coverage-gap mapping. $13M Series A (Forgepoint). SOC 2 + ISO 27001."),
    # ---- Oct 28 (2) ----
    dict(name="Bynario", hq="Milan, Italy",
         tier="niche", signal="T2", size="Startup", cluster="E",
         fund=2.3, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Autonomous appsec: frontier AI models find exploitable vulns in compiled software (no source), validate exploitability in customer context, auto-patch OSS vulns. Found Apple macOS zero-days (CVE-2026-65400 CVSS 10.0). €2.1M pre-seed (360 Capital, PranaVentures)."),
    dict(name="Dawnguard", hq="Amsterdam, Netherlands",
         tier="visionary", signal="T2", size="Startup", cluster="N",
         fund=5.5, named=True, analyst=False, cert=True, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="AI-native secure-by-design architecture automation: generates cloud architectures from prompts, validates against security/compliance standards, emits production IaC. €5.5M pre-seed (BNVT, Curiosity, eCAPITAL). Forbes coverage. Logos: ASML, Dutch Railways (NS), FrieslandCampina. ISO 27001 + SOC 2 Type II."),
    # ---- Oct 29 (5) ----
    dict(name="AvalonX", hq="Alpharetta, GA, USA",
         tier="niche", signal="T3", size="Startup", cluster="E",
         fund=10, named=False, analyst=False, cert=True, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Continuous AI pentesting for SMBs (Artemis + proprietary 400B-param 'Aether' model trained on 9yr offensive data + 60B dark-web records). $249/mo. Up to $10M facility from Ridown Capital (related-party). CEO ex-CISO Fujitsu/Monster. T3 press-release only."),
    dict(name="Leidos UpHold Effect Agentic SOC", hq="Reston, VA, USA",
         tier="established", signal="T2", size="Enterprise", cluster="B",
         fund=0, named=False, analyst=False, cert=True, acquired=False,
         cat_native=True, breakthrough=False, incremental=True,
         note="Leidos ($17.2B rev) UpHold Effect Agentic SOC: AI agents triage alerts 24/7, build findings for human analysts with customer-controlled autonomy + auditable decisions. FedRAMP High, path to IL4/5. Runs some of the government's largest SOCs."),
    dict(name="Rubrik MCP", hq="Palo Alto, CA, USA",
         tier="established", signal="T2", size="Enterprise", cluster="A",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=True,
         note="Rubrik (NYSE RBRK) MCP server connects AI agents to Rubrik Security Cloud for context-aware backup/recovery/anomaly investigation. read-by-default/write-by-exception, admin local policy. GitHub rubrikinc/rubrik-mcp. Extends Rubrik Agent Cloud / Rubrik AI."),
    dict(name="1Password Credential Broker", hq="Toronto, Ontario, Canada",
         tier="established", signal="T2", size="Enterprise", cluster="C",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=True,
         note="1Password (150K+ business customers) Credential Broker (public preview): authenticates machine workloads + AI agents at runtime via Workload Identity Federation/OIDC, JIT scoped credentials, confidential-computing key isolation, full attribution. Part of Unified Access."),
    dict(name="Temporal Oso Agent Authorization", hq="Bellevue, WA, USA",
         tier="established", signal="T2", size="Mid-market", cluster="C",
         fund=0, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=True,
         note="Temporal ($12.55B val, $550M raised) hires Oso team to integrate agent authorization into its durable-execution engine — permissions/approvals survive retries/failures, preventing bypasses. Agent users: Cursor, OpenAI Codex."),
    dict(name="Manifold Security", hq="San Diego, CA, USA",
         tier="visionary", signal="T1", size="Startup", cluster="A",
         fund=8, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Secures autonomous endpoint AI agents at runtime. $8M seed (Costanoa). LLM Guard founders (acquired by Protect AI / PAN). GitSpawn research: git-config injection across 7 coding agents (500K+ stars, 77M+ npm), CVE-2026-71963. Agent Incident Ledger launched Oct 27."),
    # ---- Oct 30 (1) ----
    dict(name="Mars Security", hq="New York, NY, USA",
         tier="niche", signal="T3", size="Startup", cluster="B",
         fund=0, named=False, analyst=False, cert=True, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="AI-powered Intel-to-Detection engine: auto-converts intel (CISA/Mandiant/Unit42) into MITRE ATT&CK-mapped, backtested detection rules across SIEM/EDR/cloud; continuous hunts on customer telemetry. Emerged stealth Jun 2026. T3 (paid PR, design partners only). SOC 2, AWS Marketplace."),
    # ---- Oct 31 (4) ----
    dict(name="TENEX.AI", hq="Sarasota, FL, USA",
         tier="leader", signal="T1", size="Startup", cluster="B",
         fund=277, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI-native SOC & MDR: agentic triage/case creation/detection/response, human-led. $250M Series B (a16z, Crosspoint, Shield Capital) + $27M A = $277M total. Contracted revenue $25M+. Customers Grainger, Payabli. IT-Harvest Cyber 150 #1 fastest-growing 2026. President ex-Charles Schwab CISO."),
    dict(name="Osto", hq="San Francisco, CA, USA",
         tier="niche", signal="T3", size="Startup", cluster="K",
         fund=0.83, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI-native one-stop cyber platform for startups: 20+ modules (WAF/EDR/CSPM/VAPT/SOC2/ISO/HIPAA compliance/cyber-insurance/vCISO). $830K pre-seed. Founders Karmesh + Praveen Gupta (2x cybersec entrepreneurs). Customers Handpickd, Smallcase, Aftershoot. T3 early-stage."),
    dict(name="Modelyo", hq="Tel Aviv, Israel",
         tier="visionary", signal="T2", size="Startup", cluster="I",
         fund=17, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Sovereign Confidential Cloud for secure AI processing: confidential computing (TDX/SEV-SNP) + continuous attestation + zero-trust gives organizations sovereign control over data and keys. $17M (OlivTree, Seth Merrin). Partners Google/NVIDIA/CoreWeave/G42/AWS/Azure/Anthropic/OpenAI."),
    dict(name="Broadcom AgentMinder", hq="San Jose, CA, USA",
         tier="established", signal="T2", size="Enterprise", cluster="A",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=True,
         note="Broadcom (AVGO, $40B+ rev) AgentMinder: enterprise AI-agent discovery, governance and runtime access control, part of the Symantec/Carbon Black security portfolio. Policy-based runtime control for agents touching enterprise systems. T2 PR-only, no customer refs yet."),
]

CLUSTER_NAMES["N"] = "AI Security Posture Management (ASPM) / Shadow AI Governance"

for n in NEW:
    n["x"] = score_x(n["size"], n["signal"], n["fund"], n["named"],
                     n["analyst"], n["cert"], n["acquired"])
    n["y"] = score_y(n["cat_native"], n["breakthrough"], n["incremental"],
                     n["size"], n["signal"])
    n["clusterName"] = CLUSTER_NAMES[n["cluster"]]
    n["isNew"] = True


# ---- fresh per-cluster written analysis for clusters that got new orgs ----
FRESH = {
    "A": dict(
        summary="The agent control-plane cluster, already the largest, absorbs three strikingly different movers: an incumbent (Broadcom AgentMinder, folding AI-agent governance into the Symantec/Carbon Black install base), a cyber-resilience extension (Rubrik MCP, governed agent access to backup/recovery with read-by-default enforcements), and a T1 research-backed pure-play (Manifold Security, the LLM Guard founders whose GitSpawn work assigned CVEs across 7 coding agents). The field now runs the full spectrum from widely-installed platform to bleeding-edge runtime research.",
        recommendation="Track Broadcom AgentMinder and Rubrik MCP as zero-marginal-cost cohort options if you already run those estates; brief Manifold Security first — its GitSpawn CVE research is the strongest evidence this cycle that agent-runtime attacks are real and under-addressed. Owning team: AI-governance + appsec. Priority: High.",
    ),
    "B": dict(
        summary="Agentic SOC reaches its largest single capitalization yet: TENEX.AI ($277M total, a16z/Crosspoint, $25M+ contracted revenue, Grainger/Payabli logos) lands as a genuine T1 leader and resets the scale expectation for AI-native MDR. Leidos UpHold adds the federal angle (FedRAMP High agentic SOC), Mars Security contributes intel-to-detection automation (T3), and Tracecat gives the open-source SOAR path credibility with named logos. Differentiation now hinges on who owns the data plane versus who queries in place.",
        recommendation="Brief TENEX.AI now — it is the clearest 'AI-native SOC that already has real revenue and named logos' signal this cycle; ask for reference calls with Grainger/Payabli. For federal, track Leidos UpHold. Owning team: SOC. Priority: High.",
    ),
    "C": dict(
        summary="Agent identity/access governance consolidates into the incumbent stack. 1Password ships a Credential Broker (OIDC/workload identity federation + JIT scoped agent credentials), Temporal integrates Oso's agent authorization into its durable-execution engine, and Opsin ($21M, 15+ logos) maps agent intent/identity/data-access with runtime containment. The pattern: agent identity is no longer a startup-only problem — established identity and workflow vendors are absorbing it.",
        recommendation="If you run 1Password or Temporal, evaluate their native agent-credential/authorization as an incremental win; independently brief Opsin for agent behavior baselining across Copilot/Claude/ChatGPT Enterprise. Map agent (NHI) identities into IGA this quarter. Owning team: IAM + AI-governance. Priority: Med-High.",
    ),
    "E": dict(
        summary="Offensive AI keeps funding-dense and research-heavy. A Security ($37M Lightspeed/Cyberstarts, ex-Sygnia founders) industrializes cross-domain attack-path validation with compensating-control remediation; Bynario ($2.3M, Milan) finds Apple macOS zero-days with frontier models and validates exploitability rather than flagging noise; AvalonX ($10M related-party facility) targets SMB continuous pentesting at $249/mo — a T3 press-release entry to verify before trusting.",
        recommendation="Brief A Security for autonomous attack-path validation (strongest funding + pedigree this cycle); watch Bynario as a European breakthrough bet; treat AvalonX as marketing-only until independently corroborated. Owning team: offensive security + appsec. Priority: High.",
    ),
    "H": dict(
        summary="The GRC/trust cluster adds Harbor, pairing preventive agent controls with dedicated insurance for named perils (hallucination, data leakage, IP infringement) — directly alongside AIUC's audit-standard-plus-underwriting model. Agent-risk insurance is now visibly a frontier the market is financing.",
        recommendation="Track Harbor alongside AIUC as the 'who insures your agents' conversation the board will raise; brief both before your cyber-insurance renewal to understand the emerging agent-liability gap. Owning team: GRC + risk. Priority: Med.",
    ),
    "I": dict(
        summary="AI DLP/data governance adds Modelyo ($17M), a Sovereign Confidential Cloud using confidential computing (TDX/SEV-SNP) + continuous attestation so organizations keep sovereign control of data and keys even on hyperscaler AI infrastructure. This extends the cluster from 'detect exfiltration' into 'prove where data lives and who holds the key'.",
        review="",
        recommendation="For regulated/EU-sovereignty workloads, brief Modelyo as a confidential-computing control point; it answers the residency question that open-cloud AI DLP cannot. Owning team: data governance + security architecture. Priority: Med.",
    ),
    "K": dict(
        summary="Cloud/infrastructure security AI adds Osto ($830K, T3), a one-stop multi-module platform for startup security. Minor signal for the cluster — it matters to down-market buyers collapsing tool sprawl rather than to enterprise cloud-security posture.",
        recommendation="No enterprise action; Osto is a down-market tool-sprawl entrant worth a quarter's watch. Owning team: (n/a). Priority: Low.",
    ),
    "N": dict(
        summary="AISPM / shadow-AI governance forms as a NEW cluster and lands fully-formed with three distinct angles: incumbent asset discovery (Axonius Security for AI, making AI a first-class asset via IDP/browser/SaaS telemetry with no new agents), agentic posture automation (Discern Security, a six-agent loop from posture checks to remediation), and secure-by-design architecture generation (Dawnguard, generating validated cloud architectures + IaC from prompts, with ASML/Dutch Railways logos). Posture management for the AI estate is emerging as its own buying center, distinct from runtime control-plane.",
        recommendation="This new cluster deserves an immediate taxonomy decision: brief Axonius if you already run it (near-zero marginal cost shadow-AI census), Discern for an agentic posture-to-remediation loop, and Dawnguard if you want security left-shifted to architecture. Owning team: security architecture + AI-governance. Priority: High.",
    ),
}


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

# ---- new cluster N ----
n_orgs = []
for n in NEW:
    if n["cluster"] == "N":
        n_orgs.append(dict(name=n["name"], hq=n["hq"], tier=n["tier"],
                           signal=n["signal"], size=n["size"], note=n["note"],
                           x=n["x"], y=n["y"], cluster=n["cluster"],
                           clusterName=n["clusterName"], isNew=True))
clusters.append(dict(id="N", name=CLUSTER_NAMES["N"], count=len(n_orgs),
                     summary=FRESH["N"]["summary"],
                     recommendation=FRESH["N"]["recommendation"],
                     orgs=n_orgs))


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
    date="2026-11-01",
    orgCount=total,
    clusterCount=len(clusters),
    newCount=19,
    prevDate="2026-10-25",
    source="~/ai-cyber-horizon/catalogue/catalogue.csv",
    execSummary=[
        dict(
            headline="AISPM / shadow-AI governance forms as a new, starting cluster (Axonius, Discern, Dawnguard).",
            body="Three entrants arrive at once, each attacking a different layer of AI-estate posture: Axonius Security for AI makes AI a first-class asset from existing IDP/browser/SaaS telemetry; Discern Security runs a six-agent posture-to-remediation loop; Dawnguard generates validated cloud architectures + IaC from prompts (ASML/Dutch Railways logos). Posture management for the AI estate is now its own buying center, distinct from runtime control-plane.",
            action="Decide your AISPM taxonomy this quarter. Brief Axonius if already deployed (near-zero-cost shadow-AI census); brief Discern for agentic remediation; Dawnguard if you want security left-shifted to architecture.",
            tag="ASPM · High",
        ),
        dict(
            headline="Agentic SOC hits its largest capitalization yet — TENEX.AI lands at $277M with real revenue.",
            body="TENEX.AI ($250M Series B, a16z/Crosspoint/Shield Capital; $25M+ contracted revenue; Grainger/Payabli logos) is the first AI-native SOC/MDR to reach this scale and is the clearest T1 signal that 'AI-native MDR with named logos' has genuinely arrived. Leidos UpHold adds the federal angle (FedRAMP High), Tracecat validates the open-source SOAR path.",
            action="Brief TENEX.AI this week — insist on Grainger/Payabli reference calls. For a federal footprint, track Leidos UpHold.",
            tag="Agentic SOC · High",
        ),
        dict(
            headline="Agent identity/access governance is being absorbed into the incumbent stack.",
            body="1Password ships a Credential Broker (OIDC/JIT scoped agent credentials), Temporal integrates Oso agent-authorization into durable execution, and Opsin ($21M, 15+ logos) maps agent intent/identity/data-access. Agent identity is no longer a startup-only problem — established identity and workflow vendors are absorbing it.",
            action="Evaluate native agent-credential capability in 1Password/Temporal if already licensed; independently brief Opsin for agent behavior baselining across Copilot/Claude/ChatGPT Enterprise.",
            tag="Agent identity · Med-High",
        ),
        dict(
            headline="Agent-runtime vulnerabilities become a documented, CVE-backed attack surface (Manifold Security).",
            body="Manifold Security (the LLM Guard founders — acquired by Protect AI, then Palo Alto Networks) published GitSpawn: git-config command injection across 7 coding agents (500K+ stars, 77M+ npm downloads), with CVE-2026-71963 assigned. This is the strongest T1 evidence yet that agent-runtime security is a discrete, overlooked layer.",
            action="Brief Manifold Security and audit your coding-agent (Claude Code/Codex/Cursor/Goose) posture against GitSpawn; this is a concrete, reproducible exposure to close now.",
            tag="Agent runtime · High",
        ),
        dict(
            headline="Offensive AI stays funding-dense and research-heavy.",
            body="A Security ($37M, Lightspeed/Cyberstarts, ex-Sygnia) industrializes cross-domain attack-path validation; Bynario ($2.3M, Milan) finds Apple macOS zero-days with frontier models; AvalonX targets SMB continuous pentesting at $249/mo but rests on T3 press-release claims only.",
            action="Brief A Security for autonomous attack-path validation; watch Bynario as a European breakthrough; treat AvalonX as marketing-only until corroborated.",
            tag="Offensive AI · High",
        ),
        dict(
            headline="Enterprise incumbents converge on AI security across the stack.",
            body="Broadcom AgentMinder (Symantec/Carbon Black), Rubrik MCP (cyber resilience), Leidos UpHold (federal SOC), Axonius Security for AI (asset discovery), and 1Password Credential Broker all shipped AI-native capabilities this cycle — a clear signal that AI security is being folded into widely-installed platforms, not just funded startups.",
            action="The incumbents offer near-zero-marginal-cost AI-security wins in existing estates. Factor AI-native capability into RFP language and renewal negotiations now; don't buy a separate product for control you already own.",
            tag="Incumbent convergence · Med",
        ),
    ],
    topRecommendations=[
        dict(
            name="TENEX.AI",
            role="AI-native SOC / MDR (agentic triage, detection, response)",
            action="Connect with",
            domain="SOC / MDR",
            priority="High",
            body="$277M total (a16z, Crosspoint, Shield Capital); $25M+ contracted revenue; named customers Grainger and Payabli; #1 fastest-growing in IT-Harvest Cyber 150. The clearest 'AI-native SOC with real revenue and logos' signal this cycle.",
            question="How do you guarantee detection/response fidelity versus an incumbent MDR when you don't own the underlying telemetry, and can you share Grainger/Payabli reference metrics?",
        ),
        dict(
            name="Manifold Security",
            role="AI agent runtime security + agentic security research",
            action="Connect with",
            domain="AppSec + AI security",
            priority="High",
            body="LLM Guard founders (acquired by Protect AI, then Palo Alto Networks); $8M seed (Costanoa); GitSpawn research assigned CVEs across 7 coding agents (500K+ stars, 77M+ npm downloads). The strongest T1 evidence that agent-runtime attacks are real and under-addressed.",
            question="Which GitSpawn vectors remain unpatched across the major coding agents, and how does your Agent Incident Ledger evidence-and-remediate a live agent compromise?",
        ),
        dict(
            name="A Security",
            role="Autonomous offensive security / attack-path remediation",
            action="Explore / pilot",
            domain="Offensive security + appsec",
            priority="Med-High",
            body="$37M Series A (Lightspeed + Cyberstarts); ex-Sygnia founder team; continuously validates cross-domain attack paths and remediates via compensating controls — a machine-speed answer to AI-enabled attackers.",
            question="How do you scope and contain autonomous exploitation of AI applications during an engagement, and what proof-of-exploit evidence do you deliver for each finding?",
        ),
    ],
    clusterLeaders=[
        ["Control-plane", "Akto", "Primary; Lyzr OpenController; Tenet; Ultra; AIBound; Manifold Security ▲; Broadcom AgentMinder ▲; Rubrik MCP ▲"],
        ["SOC", "TENEX.AI ▲", "Mave; Mate Security; Dropzone; Securonix ABA; Leidos UpHold Effect ▲; Tracecat ▲; Mars Security ▲"],
        ["IAM", "Offroad", "Oasis Security; Okta Auth0 AI; Reco; IDENTOS PolicyArc; Opsin ▲; 1Password Credential Broker ▲; Temporal Oso ▲"],
        ["Endpoint", "Pluto Security", "Deep Instinct; Bloom Security; Sophos AI Defense; Traceforce"],
        ["Offensive", "Armadin", "Novee Security; CyberAGI (SAFE); Gray Swan AI; A Security ▲; Bynario ▲; AvalonX ▲"],
        ["AppSec/MCP", "Protect AI", "Seal Security; Dam Secure; JFrog AI-SEC; ThreatModeler NexusAI"],
        ["Email/Social", "Avanan AI", "Abnormal-adjacent: DataDome AI, SlashNext AI; Apate for scam intel"],
        ["GRC", "Optro", "Zania; OneTrust AI; Vanta AI; Clearly AI; AIUC; Harbor ▲ (agent liability insurance)"],
        ["DLP", "Varonis Atlas", "Harmonic Security; Nightfall AI; Hilt; Modelyo ▲ (sovereign confidential cloud)"],
        ["Visibility", "Recorded Future AI", "Mandiant AI; Bitsight AI; Osavul (hybrid-threat intel)"],
        ["Cloud", "Wiz AI Security", "Palo Alto Prisma Cloud AI; Upwind; Sweet Security; Osto ▲ (startup one-stop)"],
        ["ASPM", "Axonius Security for AI ▲", "Discern Security ▲; Dawnguard ▲ (secure-by-design)"],
        ["Services", "Accenture Cyber.ai", "Deloitte Cyber AI; PwC Cyber AI"],
        ["Emerging", "DataTribe", "Dream"],
    ],
    movements=dict(
        newCount=19,
        grewFrom=395,
        grewTo=total,
        newClusters=["N — AI Security Posture Management (ASPM) / Shadow AI Governance (NEW)"],
        acquisition="No verified acquisitions this cycle, but the Oso team was hired by Temporal to build agent authorization into its durable-execution engine — founder/tech talent consolidation rather than a company sale. 18 fresh orgs were found from the 2026-10-26 .. 2026-10-31 daily scans, plus one backfill (Tracecat, first seen 2026-09-29, now correctly added).",
        tierHighlights=[
            "TENEX.AI (Sarasota, FL) → leader / T1 — $277M raised; $25M+ contracted revenue; Grainger/Payabli logos; IT-Harvest Cyber 150 #1",
            "Manifold Security (San Diego, CA) → visionary / T1 — GitSpawn CVE research across 7 coding agents; LLM Guard founder pedigree",
            "Axonius Security for AI (New York, NY) → established — AI as first-class asset; Shadow AI Discovery GA",
            "A Security (New York, NY) → visionary / T2 — $37M Series A (Lightspeed + Cyberstarts), ex-Sygnia founders",
            "Modelyo (Tel Aviv, Israel) → visionary / T2 — $17M Sovereign Confidential Cloud (confidential computing)",
            "Broadcom AgentMinder (San Jose, CA) → established — AI-agent governance into Symantec/Carbon Black",
            "Dawnguard (Amsterdam, NL) → visionary / T2 — ASML/Dutch Railways logos; secure-by-design IaC generation",
        ],
        t3Flags=[
            "AvalonX (Alpharetta, GA, T3) — $10M facility is related-party (Ridown); press-release only; verify before shortlisting",
            "Mars Security (New York, NY, T3) — paid TechCrunch press release; design partners only, no customers",
            "Osto (San Francisco, CA, T3) — $830K pre-seed; early-stage one-stop platform",
        ],
        context="19 net-new orgs (395 prior → " + str(total) + "), forming one new cluster (N — ASPM/Shadow AI). TENEX.AI is the cycle's headline T1 (largest AI-native MDR capitalization). Manifold Security's GitSpawn research gives T1 evidence to agent-runtime security. Agent identity consolidated into incumbent stack (1Password, Temporal, plus Opsin). Offensive AI stayed funding-dense (A Security, Bynario, AvalonX). Incumbent convergence continued (Broadcom AgentMinder, Rubrik MCP, Leidos UpHold, Axonius Security for AI, 1Password). Tracecat was a catalogue backfill (first seen 2026-09-29). No cluster moves or acquisitions.",
    ),
    geo="The Bay Area again leads: San Jose contributes Broadcom AgentMinder and Opsin; Sunnyvale adds Discern Security; Palo Alto adds Rubrik MCP; San Francisco adds Harbor and Osto; San Diego adds Manifold Security. New York adds A Security, Axonius Security for AI, Mars Security and the Tracecat backfill. Tel Aviv adds Modelyo (sovereign confidential cloud). Europe is unusually strong: Amsterdam (Dawnguard), Milan (Bynario), plus Toronto (1Password), Bellevue (Temporal) and Reston (Leidos) for the incumbent wave. Sarasota's TENEX.AI and Alpharetta's AvalonX are notable non-hub outliers.",
)

out = dict(meta=meta, clusters=clusters)
json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
print(f"\nWrote {OUT}: orgCount={total}, clusters={len(clusters)}, newCount=19")