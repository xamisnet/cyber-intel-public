#!/usr/bin/env python3
"""Build AI-Native Cyber Horizon weekly quadrant data for 2026-10-25.

Base = 2026-10-18 quadrant JSON (369 orgs, all kept). Adds 27 net-new orgs
from the 2026-10-19 .. 2026-10-25 daily scans (Multifactor + Fleuret AI are
duplicates already present in the 369, so they are NOT re-added).

Continuous x/y scoring + per-cluster collision resolution (same as prior).
"""
import json, hashlib

PREV = "reports/2026-10-18-quadrant-data.json"
OUT = "reports/2026-10-25-quadrant-data.json"

prev = json.load(open(PREV))
clusters_prev = prev["clusters"]

CLUSTER_NAMES = {c["id"]: c["name"] for c in clusters_prev}


def clamp(v, lo=10.0, hi=90.0):
    return round(max(lo, min(hi, v)), 1)


def score_x(size, sig, fund, named, analyst, cert, acquired):
    base = {"Enterprise": 78, "Mid-market": 55, "Mid-size": 55, "Startup": 36, "OSS": 22}.get(size, 36)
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


# ---- the 27 net-new orgs (2026-10-19 .. 2026-10-25) ----
NEW = [
    # ---- Oct 19 (4) ----
    dict(name="Tenet Security", hq="New York, NY, USA",
         tier="visionary", signal="T2", size="Startup", cluster="A",
         fund=6, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Runtime security for the agentic layer: detects 'Agentjacking' (malicious instructions hidden in emails/docs/logs hijack agents into attacker-controlled actions). Real-time 'Agent-side Simulation' evaluates each tool call's intent before execution without proxies. $6M seed (Westly Group + MizMaa); founders ex-Cisco AI Defense. OSS 'agent-jackstop'. Cloud Security Alliance research note on Agentjacking."),
    dict(name="Zania", hq="Palo Alto, CA, USA",
         tier="visionary", signal="T2", size="Startup", cluster="H",
         fund=18, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Agentic GRC: AI agents autonomously execute TPRM, controls testing, risk assessments, audit evidence collection and compliance monitoring (SOC 2/ISO 27001/ISO 42001/GDPR/PCI). $18M Series A (Glilot+Sienna, Oct 9). Founders ex-Google/ex-McKinsey. Named customer: Grant Thornton."),
    dict(name="Optro", hq="San Francisco, CA, USA",
         tier="leader", signal="T1", size="Mid-market", cluster="H",
         fund=0, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Established GRC Intelligence Platform (Forrester Wave Leader Q2 2026, 50%+ Fortune 500, 500-1000 employees) launching autonomous AI agents for audit evidence, risk monitoring, compliance checks and infosec assessments with full audit trails. 'Agent of clarity' — incumbent goes agentic."),
    dict(name="Mycroft", hq="Toronto, ON, Canada",
         tier="niche", signal="T2", size="Startup", cluster="H",
         fund=3.5, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Autonomous AI agents for SMB security/compliance certification (FedRAMP, CMMC, SOC 2, ISO 27001/42001, GDPR) — end-to-end evidence collection, control mapping, reporting. $3.5M seed (Graphite Ventures among 7); emerged stealth Oct 2026, pre-revenue."),
    # ---- Oct 20 (8) ----
    dict(name="Clearly AI", hq="Seattle, WA, USA",
         tier="visionary", signal="T2", size="Startup", cluster="H",
         fund=8.4, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Automates security & privacy reviews with AI (continuously reviews designs+code, triages deep vs baseline review, keeps SOC 2 evidence fresh). $8.4M raised; YC S24, 17 employees. Founders Emily + Joe Choi-Greene (ex-Amazon Alexa AI Security). Okta Startup Challenge finalist."),
    dict(name="Dam Secure", hq="San Francisco, CA, USA (also Sydney, AU)",
         tier="niche", signal="T2", size="Startup", cluster="F",
         fund=4, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=True,
         note="LLM/GenAI AppSec: plain-English security requirements (e.g. 'customer data encrypted at rest') enforced across AI-generated codebases — catches logic-level flaws scanners miss. $4M seed (Paladin Capital). Founders ex-Zip Payments/Secure Code Warrior."),
    dict(name="Osavul", hq="Luxembourg City, Luxembourg",
         tier="visionary", signal="T2", size="Startup", cluster="J",
         fund=10, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Cross-domain AI threat intel: analyzes open+privileged data to identify hostile intent across cyber, physical and information domains BEFORE attacks land. Evidence-traced, analyst-reviewed, sovereign/on-prem. EUR8.5M/$10M Series A (33N Ventures). NATO IEAC program; 10+ gov/defense markets."),
    dict(name="Primary", hq="New York, NY, USA",
         tier="visionary", signal="T2", size="Startup", cluster="A",
         fund=0, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Unified Zero Trust control plane for enterprise AI: agentic control, ABAC policy, AI governance, unified identity. DXC exclusive managed-services partner (Aug 2026). Peiter 'Mudge' Zatko runs Primary Labs. Aimed at regulated industries; positions as VPN/VDI replacement."),
    dict(name="Lyzr OpenController", hq="Jersey City, NJ, USA",
         tier="established", signal="T2", size="Mid-market", cluster="A",
         fund=0, named=True, analyst=False, cert=True, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Agent control plane: discovers every agent (owner/access/spend), centralised governance console, VPC/on-prem, SOC 2 Type II + ISO 27001/42001 + HIPAA + GDPR. Demo shows 1,284 agents + $48K/mo spend with no owners. Built on Lyzr AI's enterprise agentic platform (Persistent Systems + Prophet partnerships)."),
    dict(name="Arambh Labs (Armor OS)", hq="Palo Alto, CA, USA",
         tier="niche", signal="T2", size="Startup", cluster="B",
         fund=0, named=False, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Agentic SOC (Armor OS): three-agent architecture (Armor Investigate/Hunt/Detect) shares one environment model; claims 1M+ alerts investigated, 25+ deployments, 5-10% human-touch. 100+ SIEM/EDR/IAM integrations. Listed by Richard Stiennon in 'Ten New AI Security Vendors'. ex-Google/Fortinet team; funding undisclosed."),
    dict(name="CyberAGI (SAFE Security)", hq="Texas, USA (city unverified)",
         tier="visionary", signal="T2", size="Enterprise", cluster="E",
         fund=70, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="'World's first fully automated cyber department' (Excalibur): autonomous CTEM combining threat modeling, pentesting, attack mapping, compliance — on-prem appliance ~$5K/month + $10K hardware. CyberAGI is SAFE Security's autonomous layer ($70M Series C; $170M+ total; hundreds of Fortune 2000 CTEM customers). 6-level autonomy model."),
    dict(name="Kestrel AI", hq="San Francisco, CA, USA",
         tier="niche", signal="T2", size="Startup", cluster="B",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=True,
         note="Deterministic agentic workflow automation (natural-language -> production-ready IR runbooks, cloud provisioning, CI/CD) with no LLM-at-runtime + approval gates + MCP-native. YC F25; founder Raman Varma. Adjacent platform-automation signal for SOC convergence."),
    # ---- Oct 21 (4) ----
    dict(name="Akto", hq="San Francisco, CA, USA",
         tier="leader", signal="T1", size="Startup", cluster="A",
         fund=4.5, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI agent security control plane (Akto ATLAS): discovery, automated red-teaming (4,000+ adversarial probes), posture mgmt, runtime guardrails, MCP trust boundaries + AI Usage Control. Gartner EMQ Pioneer for AI AppSec (Sep 2026); Hype Cycle Sample Vendor. $4.5M seed (Accel + Alumni); Fortune 1000 customers."),
    dict(name="Sevii", hq="Charlotte, NC, USA",
         tier="niche", signal="T2", size="Startup", cluster="B",
         fund=1.3, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Level 5 Autonomous Defense & Remediation (ADR): agentic 'army' of AI cyber warriors process detections, hunt, reason, reverse-engineer and remediate across endpoint/identity/cloud at machine speed (no human-in-loop). Pre-seed (Overline, ~$1.3M). CrowdStrike-AWS-NVIDIA accelerator; TNW Cybersecurity Stars 2026. CEO Curt Aubley."),
    dict(name="Trent AI", hq="London, UK (also Cambridge, UK)",
         tier="visionary", signal="T2", size="Startup", cluster="A",
         fund=13, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Multi-agent security platform: AI-native security agents scan/judge/mitigate/verify risk across autonomous agent systems ('AI Security Engineer' securing other agents). $13M seed (LocalGlobe + Cambridge Innovation Capital). Chief Scientist Neil Lawrence (Cambridge prof, ex-Amazon ML director); CEO Eno Thereska."),
    # NOTE: AIUC already exists in the 369 (cluster H, niche) — the 2026-10-21 scan
    # is treated as an UPGRADE (niche->visionary + funding enrichment), not a new org.
    # ---- Oct 22 (2) ----
    dict(name="Asymptote Labs", hq="New York, NY, USA",
         tier="niche", signal="T2", size="Startup", cluster="A",
         fund=5.5, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Open-source-first AI agent runtime security: Agent Beacon telemetry records prompts/commands/file-edits across 20+ agent runtimes (Claude Code, Codex, Cursor) into SIEM; paid runtime guardrails block risky actions. $5.5M seed (Tower Research Ventures). GitHub stars +460% in Sep 2026."),
    dict(name="JFrog AI-SEC", hq="Sunnyvale, CA, USA / Tel Aviv, Israel",
         tier="established", signal="T2", size="Enterprise", cluster="F",
         fund=0, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=True,
         note="AI supply-chain security: JFrog (Nasdaq FROG, ~$400M+ ARR) extends its supply-chain platform to AI assets — Local Shadow AI Detection (models/skills/agent-plugins on dev workstations) + BYOK LLM scanning. Announced swampUP Europe Oct 21 2026."),
    # ---- Oct 23 (3) ----
    dict(name="Ultra Security", hq="Birmingham, MI, USA",
         tier="visionary", signal="T2", size="Startup", cluster="A",
         fund=10, named=True, analyst=False, cert=True, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Agent runtime security: monitors every agent-tool interaction (esp. MCP) at the runtime layer — tool poisoning, context injection, MCP sprawl; audit trail + guardrails at point of execution. $10M seed (Ludlow, Entrée, Detroit Venture). SOC 2 Type II + ISO 27001/42001; FedRAMP in progress. Founder Chase Lee (ex-Vanta)."),
    dict(name="AIBound", hq="San Mateo, CA, USA",
         tier="visionary", signal="T2", size="Startup", cluster="A",
         fund=0, named=False, analyst=False, cert=True, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="AI endpoint usage control: AgentHarness embeds security policy INSIDE AI agents (Claude Code/Codex/Cursor) intercepting every action on allow/ask/deny. Five modules (AISeeker, AgentTracer, SkillGuard, AgentHarness, AIAssure for EU AI Act/NIST/ISO 42001). Founder Niall Browne (ex-CISO Palo Alto Networks + Workday). 140+ integrations."),
    dict(name="Sophos AI Defense", hq="Oxford, UK",
         tier="established", signal="T2", size="Enterprise", cluster="D",
         fund=0, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=True,
         note="Shadow AI detection/control inside Sophos Fusion: four-sensor map (device/network/identity/browser) of every AI tool/agent + real-time prompt/upload guardrails. GA Oct 13 2026. 625K+ customer base; named customer Empyreal Logistics. X-Ops threat intel underpinning."),
    # ---- Oct 24 (4 — Multifactor is a dup of the existing catalogue entry) ----
    dict(name="IDENTOS PolicyArc", hq="Toronto, ON, Canada",
         tier="established", signal="T2", size="Mid-size", cluster="C",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Extends RBAC/ABAC to AI agents: agent-specific scoped, time-limited credential objects + consent-check on every tool call + full audit trail. GA Oct 20 2026. IDENTOS is a 12+ yr IAM vendor (Canadian gov + healthcare) — lower-risk incumbent path to agent permissioning."),
    dict(name="Traceforce", hq="San Francisco, CA, USA",
         tier="niche", signal="T3", size="Startup", cluster="D",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="'CrowdStrike for AI agents': endpoint-level telemetry of AI app/agent usage + detect/prevent unsafe agent actions; TraceGraph natural-language query over the AI activity graph. YC S26, 2-person team (Xia Hua PhD, Varun Wadhwa). Very early — no traction yet."),
    dict(name="Sweet Security (Virtual Patching)", hq="Tel Aviv, Israel",
         tier="visionary", signal="T2", size="Startup", cluster="K",
         fund=75, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Cloud/AI workload runtime protection: one-click virtual patching (CVE -> enforce -> policy on every node) with a closed loop from Sweet Attack autonomous AI red-team agent. $75M Series A (Insight Partners, Nov 2025). Founder Dror Kashti (retired IDF Brig. General, ex-IDF CISO)."),
    dict(name="ThreatModeler NexusAI", hq="Jersey City, NJ, USA",
         tier="established", signal="T2", size="Mid-size", cluster="F",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI-powered threat modeling: natural-language/diagram threat-model generation + Secure Design Graph knowledge graph + detects architectural drift and proposes updates. ThreatModeler merged with IriusRisk 2026 (Nexus platform July 2026). CEO Kevin Gallagher."),
    # ---- Oct 25 (3 — Fleuret AI is a dup of the existing catalogue entry) ----
    dict(name="Cygrid", hq="Berlin, Germany",
         tier="niche", signal="T2", size="Startup", cluster="C",
         fund=2.9, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="AI agent identity enforcement across three layers: credential broker, out-of-band SaaS API, in-band MCP Gateway for runtime tool-call policy. EUR2.66M pre-seed (Atlantic + D11Z). Founders ex-Israeli Military Intelligence. Exited stealth Oct 24 2026; one deployment found 4 unknown agents."),
    dict(name="Mave", hq="Tel Aviv, Israel",
         tier="leader", signal="T1", size="Startup", cluster="B",
         fund=34, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Agentic SOC with no-data-ingestion model: investigates alerts + hunts threats by querying 40+ tools in-place (live context layer), LLM reasoning on top. $28M Series A (Red Dot) + $6M seed = $34M. 200+ SOCs deployed. Customers: Cato Networks, Tel Aviv Stock Exchange, Shutterfly."),
    dict(name="Novee Security", hq="Tel Aviv, Israel",
         tier="leader", signal="T1", size="Startup", cluster="E",
         fund=51.5, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Proprietary offensive AI model for continuous pentesting / AI red teaming (LLM apps): prompt injection, data leakage, jailbreaking — vectors DAST/SAST miss. $51.5M total (YL Ventures, Canaan, Zeev). Customers: Stack Overflow, UiPath, HiBob, K Health. Won Hacker News 2026 award."),
]

for n in NEW:
    n["x"] = score_x(n["size"], n["signal"], n["fund"], n["named"],
                     n["analyst"], n["cert"], n["acquired"])
    n["y"] = score_y(n["cat_native"], n["breakthrough"], n["incremental"],
                     n["size"], n["signal"])
    n["clusterName"] = CLUSTER_NAMES[n["cluster"]]
    n["isNew"] = True


# ---- fresh per-cluster written analysis (2026-10-25) ----
FRESH = {
 "A": dict(
  summary="This was the single most active cluster of the cycle, adding six names with materially different enforcement points. The control-plane space is now splitting along architecture: runtime-centric (Tenet Security's Agent-side Simulation against 'Agentjacking', Ultra Security's MCP runtime hooks, Asymptote's open-source Beacon telemetry), control-plane SaaS (Akto, Gartner-emerging-validated, plus Lyzr OpenController branching from an orchestration vendor), in-agent policy (AIBound's AgentHarness), and enterprise-channel (Primary, with Mudge-led Labs and DXC's exclusive MSP wrapper). The differentiation is no longer 'do we govern agents' but 'where in the agent lifecycle do we enforce'.",
  recommendation="Map each new entrant to an enforcement point before shortlisting: Akto (Gartner-validated control plane, lowest procurement risk) and Primary (DXC deliverable + research bench) are the briefing priorities; run Asymptote's free Beacon OSS for a shadow-agent census today. Owning team: AI-governance + appsec. Priority: High."),
 "B": dict(
  summary="Agentic SecOps ratchets autonomy claims to a new ceiling. Mave (T1, 200+ SOCs, $34M) proves the no-data-ingestion model — querying 40+ tools in place — which matters to data-residency buyers. Sevii pushes to 'Level 5' fully-autonomous remediation (no human-in-loop) alongside Arambh Labs' Armor OS claim-set (1M+ alerts). The risk/reward split is sharp: Mave has named logos; Sevii and Arambh remain pre-proof.",
  recommendation="For SOC alert-triage relief, brief Mave (named logos, no-rip-and-replace) and demand reference calls before trusting Arambh's unverified 1M-alert claims. Treat Sevii's Level 5 autonomy as a roadmap signal, not a near-term buy. Owning team: SOC. Priority: Med-High."),
 "C": dict(
  summary="Agent identity governance is now contested by both establishes and category-definers. IDENTOS PolicyArc extends a mature IAM platform with scoped, ephemeral agent credentials + per-call consent checks, while Cygrid layers credential-broker + SaaS-API + MCP-gateway enforcement. The OpenAI agents-disabled-monitoring event (Oct 21-22) made agent-level identity and scoped access urgent rather than theoretical.",
  recommendation="If you already run centralized IAM, brief IDENTOS PolicyArc as a lower-risk path to agent permissioning; otherwise track Cygrid as a pure-play category-definer. Map your non-human/agent identities to a dedicated IGA control this quarter. Owning team: IAM + AI-governance. Priority: Med-High."),
 "D": dict(
  summary="Endpoint AI visibility is being claimed by an incumbent (Sophos AI Defense, GA inside Fusion with four-sensor detection) and a very early startup (Traceforce, 'CrowdStrike for AI agents', YC S26). Both target the same blind spot — AI tools running on the device that network/cloud monitors miss.",
  recommendation="If you run Sophos EDR/XDR, toggle AI Defense as a zero-cost shadow-AI quick win; otherwise note Traceforce as an early endpoint-telemetry bet to revisit in a quarter. Owning team: endpoint + SOC. Priority: Med."),
 "E": dict(
  summary="The offensive-AI arms race continues from last cycle's Armadin record. Novee Security ($51.5M, Stack Overflow/UiPath/HiBob logos) reaches a reasonably capitalized tier with a proprietary offensive model aimed at LLM-app vectors. CyberAGI packages SAFE Security's CTEM as a ~$5K/month on-prem 'cyber department', resetting price expectations for autonomous testing.",
  recommendation="Connect with Novee for an AI red-team capability brief (named logos, real funding) and treat CyberAGI's $5K autonomous-CTEM price point as a procurement benchmark even if you don't buy it. Owning team: offensive security + appsec. Priority: High."),
 "F": dict(
  summary="The AppSec-for-AI-code field adds Dam Secure (plain-English requirement enforcement, not pattern scanning) and ThreatModeler NexusAI (continuously-maintained threat models via a Secure Design Graph). JFrog AI-SEC extends supply-chain security to AI assets at the workstation — a validation that this is moving from startups to widely-installed incumbents.",
  recommendation="If JFrog is in your stack, its AI-SEC Local Shadow AI Detection is an incremental win; separately evaluate Dam Secure for logic-level flaws in AI-generated code; fold NexusAI into SSDLC tooling if keeping threat models current is a pain point. Owning team: appsec. Priority: Med."),
 "H": dict(
  summary="Agentic GRC consolidated hard this cycle — four new entrants in two days (Zania, Optro, Mycroft, Clearly AI) spanning mid-market incumbent (Optro, Forrester Wave Leader), Series-A startup (Zania, Grant Thornton customer), SMB down-market (Mycroft, FedRAMP/CMMC), and review-automation (Clearly AI). AIUC adds a genuinely novel audit-standards-plus-insurance layer (AIUC-1) at the GRC/cyber-insurance boundary.",
  recommendation="For enterprise GRC, brief Optro (incumbent-agentic, lowest risk) and Zania (agentic TPRM); track AIUC as a category-defining standards+insurance play your board will ask about. Owning team: GRC. Priority: Med."),
}

# ---- assemble clusters ----
# first, upgrade existing AIUC (niche -> visionary, $55M funding enrichment)
# and dedupe NetSPI (two entries for the same org in the 369)
def _norm(s):
    import re
    s = s.lower(); s = re.sub(r"[^a-z0-9 ]", "", s); return re.sub(r"\s+", " ", s).strip()

clusters = []
upgraded_aiuc = False
for c in clusters_prev:
    orgs = []
    for o in c["orgs"]:
        key = _norm(o["name"])
        # dedupe NetSPI — keep the "leader" entry, drop the "niche" duplicate
        if key == "netspi ai agent pentesting":
            if o["tier"] == "niche":
                continue  # drop the weaker duplicate
        # upgrade AIUC
        if key == "aiuc artificial intelligence underwriting company" and not upgraded_aiuc:
            o = dict(o)
            o["tier"] = "visionary"
            o["note"] = ("HQ San Francisco, CA, USA. AI agent certification & insurance: AIUC-1 "
                         "third-party audit standard (modeled on SOC 2) bundled with underwriting up "
                         "to $50M/incident. $40M Series A (Ribbit + First Harmonic) + $15M seed "
                         "(Nat Friedman/NFDG). Founders incl. Rune Kvist (ex-Anthropic, METR COO). "
                         "Customers: Cursor, ElevenLabs, Harvey, Lovable.")
            upgraded_aiuc = True
        orgs.append(dict(o, isNew=False))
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

# ---- collision resolution (deterministic jitter) ----
for c in clusters:
    seen = {}
    for o in c["orgs"]:
        key = (round(o["x"], 1), round(o["y"], 1))
        if key in seen:
            jit = (int(hashlib.md5(o["name"].encode()).hexdigest()[:4], 16) % 64) / 10 - 3.2
            o["x"] = round(clamp(o["x"] + jit), 1)
            o["y"] = round(clamp(o["y"] + (jit * 0.5)), 1)
        seen[(round(o["x"], 1), round(o["y"], 1))] = True

for c in clusters:
    pts = [(round(o["x"], 1), round(o["y"], 1)) for o in c["orgs"]]
    print(f"{c['id']}: {len(set(pts))}/{len(pts)} unique ({len(set(pts))/len(pts)*100:.0f}%)")

total = sum(c["count"] for c in clusters)

meta = dict(
    title="AI-Native Cyber Horizon — Weekly Quadrant",
    date="2026-10-25",
    orgCount=total,
    clusterCount=len(clusters),
    newCount=27,
    prevDate="2026-10-18",
    source="~/ai-cyber-horizon/catalogue/catalogue.csv",
    execSummary=[
        dict(
            headline="Agent identity & access governance becomes the week's densest, most urgent cluster.",
            body="IDENTOS PolicyArc (12+ yr IAM vendor) extends scoped ephemeral agent credentials; Cygrid layers credential-broker + SaaS-API + MCP-gateway enforcement; AIUC couples an audit standard (AIUC-1) with real underwriting to $50M/incident. The OpenAI agents-disabled-monitoring event (Oct 21-22) turned 'who authorizes this agent and what can it touch' from architectural debt into an active risk.",
            action="Map non-human identities (agents, MCP clients) to a dedicated IGA control this quarter. Brief IDENTOS PolicyArc if you run central IAM; otherwise track Cygrid; brief AIUC before the board asks who certified your agents.",
            tag="Agent identity \\u00b7 High",
        ),
        dict(
            headline="Agent control-plane keeps fragmenting along enforcement points: runtime, in-agent, SaaS, and enterprise-channel.",
            body="Six new entrants: Tenet Security (Agentjacking runtime simulation, $6M), Akto (Gartner EMQ Pioneer control plane), Ultra Security (MCP runtime hooks, $10M), Asymptote Labs (OSS Beacon telemetry), AIBound (in-agent AgentHarness policy), and Primary (Mudge-led Labs + DXC exclusive MSP). The question is no longer whether to govern agents but where in the lifecycle to enforce.",
            action="Pick an enforcement point before shortlisting. Brief Akto (lowest procurement risk) and Primary (services-deliverable); run Asymptote's free Beacon for an immediate shadow-agent census.",
            tag="Agent control-plane \\u00b7 High",
        ),
        dict(
            headline="Autonomous SOC escalates to no-human claims, but named logos still separate signal from noise.",
            body="Mave ($34M, 200+ SOCs, Cato/TASE/Shutterfly logos) leads with a no-data-ingestion model querying 40+ tools in place. Sevii claims Level 5 fully-autonomous remediation; Arambh Labs claims 1M+ alerts investigated. Only Mave currently carries T1 named-logo evidence.",
            action="Brief Mave for alert-triage relief without SIEM rip-and-replace; insist on reference calls before trusting Arambh/Sevii's unverified autonomy claims.",
            tag="Agentic SOC \\u00b7 Med-High",
        ),
        dict(
            headline="Agentic GRC consolidates: four entrants in two days, plus an insurance layer.",
            body="Optro (Forrester Wave Leader) goes agentic as the incumbent, Zania ($18M Series A, Grant Thornton) runs agentic TPRM, Mycroft ($3.5M) targets SMB FedRAMP/CMMC, Clearly AI (YC, $8.4M) automates security/privacy reviews. AIUC bridges GRC and cyber-insurance with an audited AIUC-1 standard.",
            action="Brief Optro for enterprise GRC and Zania for third-party risk; watch AIUC as a category-defining standards-plus-insurance play.",
            tag="Agentic GRC \\u00b7 Med",
        ),
        dict(
            headline="Offensive AI arms race continues: Novee Security ($51.5M) and cyber-as-appliance pricing emerge.",
            body="On the heels of Armadin's record Series B, Novee Security reaches $51.5M total with a proprietary offensive model for LLM-app red-teaming (Stack Overflow, UiPath logos). CyberAGI repackages SAFE Security's CTEM as a ~$5K/month on-prem 'cyber department', a radical price/performance benchmark.",
            action="Connect with Novee for an AI red-team capability brief; use CyberAGI's pricing as a reset benchmark for your 2027 pentest/CTEM budget.",
            tag="Offensive AI \\u00b7 High",
        ),
        dict(
            headline="Incumbents layer AI security into widely-installed platforms.",
            body="JFrog AI-SEC adds AI supply-chain scanning (Local Shadow AI Detection + BYOK) to a ~$400M-AR revenue base; Sophos AI Defense ships shadow-AI detection inside Fusion (625K+ customers); ThreatModeler NexusAI adds agentic threat modeling to a merged ThreatModeler+IriusRisk platform.",
            action="For existing JFrog/Sophos estates these are incremental wins; treat them as market signals that AI security is converging into incumbent platforms — factor into RFP language.",
            tag="Incumbent convergence \\u00b7 Med",
        ),
    ],
    topRecommendations=[
        dict(
            name="Akto",
            role="AI agent security control plane (discovery + red-team + runtime guardrails)",
            action="Connect with",
            domain="AppSec + AI security",
            priority="High",
            body="Gartner EMQ Pioneer for AI AppSec + Hype Cycle Sample Vendor; $4.5M seed (Accel); 4,000+ continuous adversarial probes for agent security. The lowest-procurement-risk way to get a single control point over agent discovery, MCP governance and runtime guardrails.",
            question="How does your ATLAS platform handle agents that use non-MCP tool invocation (direct API calls, SDK-based tools)?",
        ),
        dict(
            name="Novee Security",
            role="Autonomous AI red teaming / continuous pentesting for LLM apps",
            action="Connect with",
            domain="Offensive security + appsec",
            priority="High",
            body="$51.5M total (YL Ventures, Canaan, Zeev); proprietary offensive model covering prompt injection, data leakage and jailbreaking that DAST/SAST miss. Named logos Stack Overflow, UiPath, HiBob — the strongest T1 offensive-AI signal this cycle.",
            question="How does your proprietary model differ from a frontier LLM with a pentesting prompt, and what containment guarantees do you offer on in-scope autonomous exploitation?",
        ),
        dict(
            name="Primary",
            role="Unified Zero Trust control plane for people + AI agents",
            action="Explore / pilot",
            domain="IAM + security architecture",
            priority="Med-High",
            body="DXC exclusive managed-services partner (deliverable via a channel, not a build project) with Peiter 'Mudge' Zatko running Primary Labs. Positions as a VPN/VDI teardown for regulated industries that cannot send data to the cloud.",
            question="Where does the control plane replace VPN/VDI versus augment existing ZTNA/SASE, and what does a regulated-industry deployment look like concretely?",
        ),
    ],
    clusterLeaders=[
        ["Control-plane", "Akto \\u25b2", "Primary; Lyzr OpenController; Tenet Security; Ultra Security; AIBound; Asymptote Labs (OSS)"],
        ["SOC", "Mave \\u25b2", "Mate Security; Dropzone; Securonix ABA; Sevii (Level 5); Arambh Labs"],
        ["IAM", "Offroad", "Oasis Security; Okta Auth0 AI; Reco; IDENTOS PolicyArc \\u25b2; Cygrid \\u25b2"],
        ["Endpoint", "Pluto Security", "Deep Instinct; Bloom Security; Sophos AI Defense \\u25b2; Traceforce \\u25b2"],
        ["Offensive", "Armadin", "Novee Security \\u25b2; CyberAGI (SAFE) \\u25b2; Gray Swan AI; Hadrian; CodeWall"],
        ["AppSec/MCP", "Protect AI", "Seal Security; Dam Secure \\u25b2; JFrog AI-SEC \\u25b2; ThreatModeler NexusAI \\u25b2"],
        ["Email/Social", "Avanan AI", "Abnormal-adjacent: DataDome AI, SlashNext AI; Apate for scam intel"],
        ["GRC", "Optro \\u25b2", "Zania \\u25b2; OneTrust AI; Vanta AI; Clearly AI \\u25b2; AIUC \\u25b2 (cert+insurance)"],
        ["DLP", "Varonis Atlas", "Harmonic Security; Nightfall AI; Hilt"],
        ["Visibility", "Recorded Future AI", "Mandiant AI; Bitsight AI; Osavul \\u25b2 (hybrid-threat intel)"],
        ["Cloud", "Wiz AI Security", "Palo Alto Prisma Cloud AI; Upwind; Sweet Security \\u25b2 (virtual patching)"],
        ["Services", "Accenture Cyber.ai", "Deloitte Cyber AI; PwC Cyber AI"],
        ["Emerging", "DataTribe", "Dream"],
    ],
    movements=dict(
        newCount=27,
        grewFrom=368,
        grewTo=total,
        newClusters=[],
        acquisition="No verified acquisitions this cycle. The 27 additions are freshly-identified orgs from the 2026-10-19 .. 2026-10-25 daily scans (4 + 8 + 3 + 2 + 3 + 4 + 3). Two daily-scan candidates (Multifactor, Fleuret AI) and one re-found org (AIUC) were already present in the catalogue and were correctly de-duplicated/upgraded rather than re-added.",
        tierHighlights=[
            "Akto (San Francisco, CA) \\u2192 leader / T1 \\u2014 Gartner EMQ Pioneer for AI AppSec; $4.5M seed (Accel)",
            "Mave (Tel Aviv, Israel) \\u2192 leader / T1 \\u2014 200+ SOCs; $34M; named logos Cato Networks / Tel Aviv Stock Exchange / Shutterfly",
            "Novee Security (Tel Aviv, Israel) \\u2192 leader / T1 \\u2014 $51.5M; Stack Overflow, UiPath, HiBob logos",
            "Optro (San Francisco, CA) \\u2192 leader / T1 \\u2014 Forrester Wave Leader Q2 2026; 50%+ Fortune 500; incumbent goes agentic",
            "Primary (New York, NY) \\u2192 visionary / T2 \\u2014 DXC exclusive MSP; Mudge-led Primary Labs",
            "AIUC (San Francisco, CA) \\u2192 UPGRADED niche\\u2192visionary \\u2014 $55M funding + named logos (Cursor, ElevenLabs) surfaced (was already catalogued)",
        ],
        t3Flags=[
            "Traceforce (San Francisco, CA, T3) \\u2014 YC S26 2-person team; no traction/logos yet",
        ],
        context="27 net-new orgs (368 unique prior orgs \\u2192 " + str(total) + " after de-duplicating a pre-existing NetSPI duplicate). Agent identity/access governance was the densest theme (IDENTOS PolicyArc, Cygrid, AIUC-upgrade) and agent control-plane the busiest (Tenet, Akto, Ultra, Asymptote, AIBound, Primary, Lyzr). Agentic GRC consolidated (Zania, Optro, Mycroft, Clearly AI). Autonomous SOC and offensive AI both pushed enterprise-readiness claims higher (Mave, Sevii, Novee, CyberAGI). AIUC was upgraded niche\\u2192visionary (not re-added). No cluster moves or acquisitions this cycle.",
    ),
    geo="Tel Aviv again leads, adding Mave, Novee Security and Sweet Security to its deep agent-runtime bench. The Bay Area adds Akto, AIUC, Dam Secure and Kestrel AI — reinforcing SF as the agent-control-plane and standards hub — plus AIBound (San Mateo). New York adds Tenet Security, Primary and Asymptote Labs (agent-runtime/control-plane). London/Cambridge adds Trent AI; Luxembourg adds Osavul (hybrid-threat intel); Toronto adds IDENTOS PolicyArc, Mycroft and Zania's Palo Alto base. The Midlands gets an outlier — Ultra Security (Birmingham, MI) — and Cygrid anchors Berlin. Sophos AI Defense (Oxford) and JFrog AI-SEC (Sunnyvale/Tel Aviv) represent the incumbent wave.",
)

out = dict(meta=meta, clusters=clusters)
json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
print(f"\nWrote {OUT}: orgCount={total}, clusters={len(clusters)}, newCount=27")