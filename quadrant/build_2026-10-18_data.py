#!/usr/bin/env python3
"""Build AI-Native Cyber Horizon weekly quadrant data for 2026-10-18.

Base = 2026-10-11 quadrant JSON (343 orgs, all kept). Adds 26 new orgs.
Continuous x/y scoring + per-cluster collision resolution.
"""
import json

PREV = "reports/2026-10-11-quadrant-data.json"
OUT = "reports/2026-10-18-quadrant-data.json"

prev = json.load(open(PREV))
meta_prev = prev["meta"]
clusters_prev = prev["clusters"]

# ---- cluster metadata (id, name) reference ----
CLUSTER_NAMES = {c["id"]: c["name"] for c in clusters_prev}

# ---- x/y continuous scoring ----
def clamp(v, lo=10.0, hi=90.0):
    return round(max(lo, min(hi, v)), 1)


def score_x(size, sig, fund, named, analyst, cert, acquired):
    """Enterprise readiness / maturity."""
    base = {
        "Enterprise": 78, "Mid-market": 55, "Startup": 36, "OSS": 22,
    }.get(size, 36)
    if fund >= 100: base += 10
    elif fund >= 20: base += 5
    if named: base += 12
    if analyst: base += 8
    if cert: base += 4
    if acquired: base += 12
    # signal weighting nudges
    base += {"T1": 2, "T2": 0, "T3": -3}.get(sig, 0)
    return clamp(base)


def score_y(cat_native, breakthrough, incremental, size, sig):
    """AI nativeness / innovation."""
    base = 84 if cat_native else 72
    if breakthrough: base += 8
    if incremental: base -= 12
    # startup innovation boost
    if size == "Startup":
        base += 4
    elif size == "OSS":
        base += 3
    base += {"T1": 3, "T2": 1, "T3": 0}.get(sig, 0)
    return clamp(base)


# ---- the 26 new orgs ----
# fields: name, hq, tier, signal, size, cluster, note, xr/xc scoring flags
NEW = [
    dict(name="NVIDIA Open Agent Safety Platform", hq="Santa Clara, CA, USA",
         tier="leader", signal="T1", size="Enterprise", cluster="A",
         fund=0, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="OpenShell (open-source secure agent runtime boundary) + Sentry (out-of-band watchdog on BlueField-4 DPUs with in-silicon millisecond quarantine). Announced by Jensen Huang with 100+ partners incl. Salesforce (OpenShell integrated with Slack). Category-defining: agent governance moving into hardware."),
    dict(name="Securonix Advanced Behavioral Analytics (ABA)", hq="Plano, TX, USA",
         tier="established", signal="T2", size="Enterprise", cluster="B",
         fund=0, named=False, analyst=False, cert=True, acquired=False,
         cat_native=True, breakthrough=False, incremental=True,
         note="Adds Agent & Entity Behavior Analytics (AEBA) to UEBA: surfaces technically-permitted but operationally-abnormal agent activity at machine speed, correlated with identity/data/context. Pairs with ISO/IEC 42001-certified AI Management System (indep. audited) covering 'Sam' agentic AI. GA now."),
    dict(name="Varonis Atlas", hq="New York, NY, USA",
         tier="leader", signal="T1", size="Enterprise", cluster="I",
         fund=0, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="End-to-end AI security platform: shadow-AI discovery, context-aware risk detection, AI pen-testing (prompt injection/jailbreak), real-time AI Gateway runtime guardrails, and DSPM across training repos + agent permission scopes. Named Pace Setter (Established Vendors) in Gartner EMQ for AI Application Security (Sep 2026)."),
    dict(name="Zaperon", hq="Delhi, India",
         tier="niche", signal="T2", size="Startup", cluster="C",
         fund=0.9, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Identity-centric SSE repositioned for the agentic era: identity + data security + AI governance for human and non-human (agent) identities, with context-aware policies on access to sensitive data/cloud. Seed INR 7cr (~$0.9M) led by Inflection Point Ventures (Oct 2026). Founded 2021; banking/healthcare/mfg/gov clients."),
    dict(name="Tencent AI-Infra-Guard", hq="Shenzhen, China",
         tier="visionary", signal="T2", size="OSS", cluster="E",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Full-stack AI red-teaming platform from Tencent Zhuque Lab: Agent Scan, Skills Scan, MCP scan, AI-infra scan + LLM jailbreak eval (OpenClaw). 6.8k GitHub stars, 1,948 commits, weekly CVE rule batches. Apache-2.0. Distinctive for spanning the whole AI supply chain vs model-only testing."),
    dict(name="OpenLeash", hq="Unknown (solo/remote)",
         tier="niche", signal="T3", size="Startup", cluster="A",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="'AV for AI' by Max Brin (HyperWrite founder): intercepts agent intentions in real time, pauses and asks for user approval on disallowed actions (human-in-the-loop authorization). Several hundred users + 4 orgs (SecurityWeek feature). No funding; single founder."),
    dict(name="Reco", hq="Tel Aviv, Israel (US ops)",
         tier="leader", signal="T1", size="Startup", cluster="C",
         fund=140, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI governance for SaaS (Salesforce, M365) expanding into agent security: discover/assess/remediate agent identity and access risk. $55M strategic led by AT&T Ventures (Sep 2026) to $140M total; AT&T is investor AND customer. CEO Ofer Klein."),
    dict(name="Armadin", hq="Redwood City, CA, USA",
         tier="leader", signal="T1", size="Startup", cluster="E",
         fund=445, named=True, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Kevin Mandia's 'effective autonomous security': always-on agentic swarms that chain vulnerabilities and hack like attackers (continuous autonomous pentest + defense). $255.5M Series B (Oct 2026) co-led by a16z + Accel at $2.5B+, ~$445M total — among the largest agentic-security raises to date."),
    dict(name="HelmGuard", hq="London, UK",
         tier="niche", signal="T2", size="Startup", cluster="H",
         fund=7.3, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Agentic GRC for regulated sectors: AI agents automate risk/compliance documentation; agent assurance layer evaluates runtime agent behavior; 'Verified Risk Network' replaces static compliance docs. Co-founded by ex-Palantir exec John Daley. Seed co-led Infinity + Frontline."),
    dict(name="Fleuret AI", hq="Paris, France",
         tier="niche", signal="T2", size="Startup", cluster="E",
         fund=4.7, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI agentic penetration testing automating vulnerability discovery + exploitation. EUR4M pre-seed led by RAISE Ventures with security-founder angels (GitGuardian, Vade, Stoik CEOs). Founder Yanis Grigy. HQ Paris."),
    dict(name="Airia", hq="Unknown",
         tier="niche", signal="T3", size="Startup", cluster="A",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI agent orchestration platform with built-in security controls. Early-stage; minimal public details. Signal: T3 (marketing only)."),
    dict(name="SpiderSilk", hq="Tel Aviv, Israel",
         tier="established", signal="T2", size="Startup", cluster="B",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI-native exposure management with an Autonomous SOC AI Agent; continuously defends against non-coded vulns, brand risk, source-code exposure, third-party weaknesses. Sells to enterprise security teams."),
    dict(name="CyberSentriq (SentriqAI)", hq="UK",
         tier="established", signal="T2", size="Mid-market", cluster="G",
         fund=0, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="SentriqAI: AI-driven unified email security for MSPs (adaptive engine on sender/domain/auth/links/intent/history) + M365 backup, DNS filtering, archiving, SAT. 3,200+ MSP partners protecting 150k+ SMBs."),
    dict(name="OWASP Agentic Skills Top 10", hq="Unknown (global OSS)",
         tier="visionary", signal="T1", size="OSS", cluster="F",
         fund=0, named=False, analyst=True, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="OWASP Top 10 for AI agent skills/plugins (Universal Skill Format): prompt-injection, insecure tool permissions, data leakage via skills. Covered by DarkReading. Industry-standard framework relevance."),
    dict(name="Harmonic Security", hq="London, UK",
         tier="leader", signal="T1", size="Startup", cluster="I",
         fund=76, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Workforce AI governance (founders ex-Digital Shadows, sold to ReliaQuest): custom small LMs classify each AI task, identify sensitive-data exposure + personal-account use, apply real-time controls across browser/desktop/agentic workflows. $50M Series B (Crosspoint) to $76M. Customers: Cisco, Anthropic, Perplexity."),
    dict(name="Pluto Security", hq="Tel Aviv, Israel / US",
         tier="leader", signal="T1", size="Startup", cluster="D",
         fund=42, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="AI agent runtime security: endpoint sensors via existing EDR/device mgmt monitor all AI tool activity (skills, MCP, prompts, processes) with on-device models for real-time intervention. $42M total ($8.5M seed + $34M Series A); $2M ARR in 6 mo, 30+ customers (Oscar Health, Workato, Sixt, AlphaSense)."),
    dict(name="CodeWall", hq="London, UK",
         tier="niche", signal="T2", size="Startup", cluster="E",
         fund=4, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Autonomous AI agents executing multi-step exploit chains (not single-vector scanning). Published verified exploitation of McKinsey's Lilli AI (SQLi, covered by The Register), BCG AI, Bain AI. ~3 staff. Pre-seed ~$4M."),
    dict(name="Kontext", hq="Unknown",
         tier="niche", signal="T3", size="Startup", cluster="A",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI agent task-aware runtime security: monitors what task an agent performs and enforces context-specific policies. Free tier available. Signal: T2/T3."),
    dict(name="Outerlimit", hq="Unknown",
         tier="niche", signal="T3", size="Startup", cluster="A",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="AI agent perimeter security: governs which external services and APIs agents may interact with. Signal: T2/T3."),
    dict(name="Capsule Security", hq="Tel Aviv, Israel",
         tier="visionary", signal="T2", size="Startup", cluster="A",
         fund=7, named=False, analyst=False, cert=True, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Runtime security for AI agents: Capsule-1 fine-tuned small LM scores whether a proposed tool call fits the authorized task (71ms, 98% accuracy on StepShield). 'Intent is the new perimeter.' SOC2 certified; NVIDIA Nemotron partnership; supports Cursor, Claude Code, Copilot, ServiceNow, Agentforce. $7M seed."),
    dict(name="Hilt", hq="Chattanooga, TN, USA",
         tier="niche", signal="T2", size="Startup", cluster="I",
         fund=4.7, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Kernel-level data breach prevention using graph neural networks (monitors data movement across cloud/computers/networks at kernel level). $4.2M seed (Array Ventures, Base10) + $500K pre-seed. Hedge-fund customers ($1-2M contract). 11 employees."),
    dict(name="Apate", hq="Sydney / Macquarie Park, Australia",
         tier="visionary", signal="T2", size="Startup", cluster="G",
         fund=9.75, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Deploys thousands of AI agents masquerading as victims to engage scammers (calls, messages, email, social) gathering fraud intel. Macquarie Uni spinout. $8.15M seed (Lobby Capital) + A$2.5M. Customers: Commonwealth Bank (prod since 2025), TPG Telecom (280k scam calls diverted in 6-wk trial)."),
    dict(name="BeeSafe AI", hq="San Francisco, CA, USA",
         tier="niche", signal="T2", size="Startup", cluster="G",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Frontier-model layer for social-engineering defense: undercover AI agents engage attackers, expose hidden infrastructure, convert adversarial conversations into intel. YC W26. 3 employees. Targeting financial services/gov. No public funding/customers yet."),
    dict(name="Mozilla Firefox Enterprise", hq="San Francisco, CA, USA",
         tier="visionary", signal="T2", size="Enterprise", cluster="A",
         fund=0, named=False, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=False, incremental=False,
         note="Enterprise browser with built-in AI governance: block/warn on pasting data into AI, restrict AI tools, disable browser AI features, extend existing DLP (Trellix, Broadcom) into the browser. Independent Gecko engine diversity. Self-hosted dashboard. Paid sub."),
    dict(name="Aurascape", hq="Santa Clara, CA, USA",
         tier="visionary", signal="T1", size="Startup", cluster="A",
         fund=62.8, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="AI-native security platform securing employee AI use (shadow AI, DLP) AND agentic AI (MCP tool-call governance): AI Proxy + Zero-Bypass MCP Gateway cryptographically signs/verifies every tool call. Cross-call lineage. Built 2023 from scratch. $50M Series A (Mayfield+Menlo), $62.8M total."),
    dict(name="Veria Labs", hq="San Francisco, CA, USA",
         tier="niche", signal="T2", size="Startup", cluster="E",
         fund=0, named=True, analyst=False, cert=False, acquired=False,
         cat_native=True, breakthrough=True, incremental=False,
         note="Autonomous AI pentesting agent: maps attack surface, proves real exploits (no FPs), chains low-severity bugs into high-impact exploits, auto-generates patches. YC F25. Ex-#1 US CTF team. Customers: PostHog, Phantom, Ripple, Pydantic, Infisical, LiteLLM."),
]

# compute x/y
for n in NEW:
    n["x"] = score_x(n["size"], n["signal"], n["fund"], n["named"],
                     n["analyst"], n["cert"], n["acquired"])
    n["y"] = score_y(n["cat_native"], n["breakthrough"], n["incremental"],
                     n["size"], n["signal"])
    n["clusterName"] = CLUSTER_NAMES[n["cluster"]]
    n["isNew"] = True

# ---- fresh per-cluster written analysis (2026-10-18) ----
FRESH = {
 "A": dict(
  summary="Agent control-plane is now the market's defining category, and this cycle it went hardware. NVIDIA's Open Agent Safety Platform (OpenShell runtime boundary + Sentry on BlueField-4 DPUs) pulls enforcement into silicon with 100+ partners including Salesforce. Around it sits a dense application-layer cohort: Aurascape (MCP Zero-Bypass Gateway), Capsule Security (intent-scoring small LM), Kontext/Outerlimit/OpenLeash (task/perimeter/human-in-the-loop authorization), Mozilla Firefox Enterprise (browser-level AI governance). Onyx and Straiker remain the funded leaders. The mechanisms are fragmenting across enforcement points — silicon, gateway, runtime, browser — a sign the category is cohering while the 'best control plane' is still contested.",
  recommendation="Pick an enforcement point before picking a vendor: if you run on NVIDIA DPUs, pilot Sentry; if you run MCP-heavy agent fleets, brief Aurascape and Capsule; if the browser is your primary AI surface, triage Mozilla Firefox Enterprise against Island/LayerX. Owning team: AI-governance + infra-security. Priority: High."),
 "B": dict(
  summary="Agentic SecOps matures toward 'abnormal-is-the-threat' analytics. Securonix ABA extends UEBA with Agent & Entity Behavior Analytics (AEBA) — surfacing technically-permitted but operationally-abnormal agent behavior — layered on an ISO 42001-certified AI Management System. SpiderSilk threads an Autonomous SOC Agent through its exposure-management core. The incumbents (Palo Alto XSIAM, CrowdStrike Charlotte AI, Microsoft Security Copilot) keep consolidating, while point players (Dropzone, Mate Security, Vega) battle on detection quality. The shift is from 'more alerts' to 'explain why this agent action is anomalous.'",
  recommendation="For SIEM refresh decisions, ask explicitly how a vendor reasons over agent/non-human identity behaviour (AEBA) versus classic user/entity behaviour. Owning team: SOC. Priority: Med."),
 "C": dict(
  summary="Agent and non-human identity governance is converging with data+identity SSE. Reco (restored; $140M, AT&T Ventures and AT&T-as-customer) expands from SaaS AI governance into agent identity-and-access risk; Zaperon repositions its identity-centric SSE for the agentic era. The category's centre of gravity is shifting from 'who is the human' to 'what is this agent permitted to do, and with which data.'",
  recommendation="Map your non-human identities (agents, service accounts, MCP clients) to a dedicated IGA/NHI control. Brief Reco on agent access risk and Zaperon if you need identity-centric SSE for a leaner stack. Owning team: IAM + AI-governance. Priority: Med."),
 "D": dict(
  summary="AI-native endpoint security gets a credible runtime entrant: Pluto Security ($42M, 30+ enterprise customers, $2M ARR in six months) deploys sensors through existing EDR/device management and uses on-device models to monitor all AI tool activity (MCP, skills, prompts, processes) in real time. This is a distinct 'agent runtime on the endpoint' angle versus traditional endpoint AI (Deep Instinct, Bloom, Bumblebee).",
  recommendation="If endpoints run local AI tools/agents, evaluate Pluto's on-device monitoring against your existing EDR's agent-visibility gap. Owning team: endpoint + AI-governance. Priority: Med."),
 "E": dict(
  summary="Offensive AI hit a records-breaking funding week. Armadin ($255.5M Series B at ~$2.5B, a16z + Accel, ~$445M total) makes continuous autonomous pentest a multi-billion-dollar category. The open-source side is equally active: Tencent AI-Infra-Guard (6.8k stars) spans agent/skills/MCP/infra scanning plus jailbreak eval. CodeWall published verified exploitation of McKinsey's Lilli and BCG/Bain AI; Fleuret AI (EUR4M) and Veria Labs (YC) extend the agentic-pentest frontier. The differentiation is moving from 'find vulns' to 'prove exploitability autonomously, in scope.'",
  recommendation="Commission an autonomous offensive-AI bake-off (Armadin vs agentic pentest point tools) against a scoped staging environment, and have SOC+appsec trial Tencent AI-Infra-Guard (free OSS) for red-teaming the AI supply chain. Owning team: offensive security + appsec. Priority: High."),
 "F": dict(
  summary="LLM/GenAI appsec and runtime security extends to the agent-skills layer. OWASP published an Agentic Skills Top 10 (prompt injection, insecure tool permissions, data leakage via skills) — a standards signal that agent-skills are now a distinct, securable surface alongside models and MCP servers. Protect AI, Seal, and Hidden Layer anchor the runtime/appsec side.",
  recommendation="Fold the OWASP Agentic Skills Top 10 into your secure-by-design agent-skill review gates. Owning team: appsec. Priority: Med."),
 "G": dict(
  summary="AI email/phishing defence now has an offensive counter-agent wing. Apate (Macquarie Uni spinout) deploys thousands of decoy agents to engage scammers and harvest fraud intel — with Commonwealth Bank and TPG Telecom production deployments. BeeSafe AI (YC) does the same for social-engineering infrastructure. CyberSentriq (3,200 MSP partners) keeps the traditional email-security channel covered. The category is splitting into 'filter the inbound' versus 'actively disrupt the attacker.'",
  recommendation="For fraud/scam-heavy exposure (banks, telcos, B2C), evaluate Apate's counter-scammer model as a complement to, not replacement for, inbound email/anti-phishing filters. Owning team: fraud + SOC. Priority: Low-Med."),
 "H": dict(
  summary="Agentic GRC takes shape: HelmGuard (ex-Palantir, $7.3M seed) automates risk/compliance documentation with AI agents and layers a runtime agent-assurance 'Verified Risk Network' replacing static compliance docs. Enterprise GRC veterans (OneTrust, Vanta, SAP, ServiceNow-adjacent) continue to bolt AI controls onto established platforms.",
  recommendation="Watch HelmGuard's agent-assurance layer as an early signal of 'continuous compliance for agents'; near-term, keep GRC tooling consolidation to established platforms. Owning team: GRC. Priority: Low."),
 "I": dict(
  summary="AI DLP / data governance consolidates into platforms. Varonis Atlas went GA as a Gartner EMQ Pace Setter, bundling AI DSPM, AI pen-testing and a runtime AI Gateway; Harmonic Security ($50M Series B; Cisco/Anthropic/Perplexity logos) brings custom small-LM task classification to workforce AI; Hilt adds kernel-level GNN-based data-breach prevention. The 'where does my data go when an agent touches it' question now has distinct platform vs point-tool answers.",
  recommendation="Compare Varonis Atlas (platform) against best-of-breed Harmonic/Pluto/Hilt before committing AI data-security budget. Explicitly test agent-permission-scope coverage, not just model/data egress. Owning team: data-security. Priority: High."),
}

# ---- assemble clusters ----
clusters = []
for c in clusters_prev:
    orgs = [dict(o, isNew=False) for o in c["orgs"]]
    # add new orgs for this cluster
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

# ---- collision resolution: ensure >=90% unique (x,y) per cluster ----
import hashlib
for c in clusters:
    seen = {}
    for o in c["orgs"]:
        key = (round(o["x"], 1), round(o["y"], 1))
        if key in seen:
            # jitter deterministically
            jit = (int(hashlib.md5(o["name"].encode()).hexdigest()[:4], 16) % 64) / 10 - 3.2
            o["x"] = round(clamp(o["x"] + jit), 1)
            o["y"] = round(clamp(o["y"] + (jit * 0.5)), 1)
        seen[(round(o["x"], 1), round(o["y"], 1))] = True

# ---- verify uniqueness ----
for c in clusters:
    pts = [(round(o["x"], 1), round(o["y"], 1)) for o in c["orgs"]]
    uniq = len(set(pts))
    pct = uniq / len(pts) * 100
    print(f"{c['id']}: {uniq}/{len(pts)} unique ({pct:.0f}%)")

# ---- fresh meta ----
total = sum(c["count"] for c in clusters)
meta = dict(
    title="AI-Native Cyber Horizon — Weekly Quadrant",
    date="2026-10-18",
    orgCount=total,
    clusterCount=len(clusters),
    newCount=26,
    prevDate="2026-10-11",
    source="~/ai-cyber-horizon/catalogue/catalogue.csv",
    execSummary=[
        dict(
            headline="Agent runtime governance goes hardware: NVIDIA's Open Agent Safety Platform is the cycle's defining signal.",
            body="NVIDIA launched a full-stack open agent-safety platform — OpenShell (an open secure runtime boundary on Vera CPUs) plus Sentry (an out-of-band watchdog on BlueField-4 DPUs that quarantines rogue agents in milliseconds). Announced with 100+ partners including Salesforce (which integrated OpenShell with Slack). Agent control-plane is no longer a feature of SaaS tools; it is moving into silicon and enterprise infrastructure.",
            action="Brief NVIDIA on OpenShell/Sentry and ask for an early-access pilot scope (High, AI-governance + infra-security). The DPU-based quarantine model is a materially different enforcement point from SaaS-side controls.",
            tag="Agent control-plane \u00b7 High",
        ),
        dict(
            headline="Offensive AI hits a funding record: Armadin's $255.5M Series B at ~$2.5B makes autonomous pentest a multi-billion-dollar category.",
            body="Kevin Mandia's Armadin closed a $255.5M Series B (a16z + Accel) at $2.5B+, reaching ~$445M total — one of the largest agentic-security raises ever. The same cycle added Fleuret AI (EUR4M pre-seed), CodeWall (verified exploitation of McKinsey's Lilli and BCG/Bain AI), Veria Labs, and Tencent's open-source AI-Infra-Guard red-teaming suite.",
            action="Treat always-on autonomous offensive testing as a board-level capability question, not a pentest refresh. Connect with Armadin (High) and have your appsec team trial Tencent AI-Infra-Guard (OSS, free).",
            tag="Offensive AI \u00b7 High",
        ),
        dict(
            headline="Enterprise data-security incumbents formalize AI suites: Varonis Atlas reaches GA as a Gartner Pace Setter; Securonix ships AEBA.",
            body="Varonis Atlas (GA) was named a Pace Setter in Gartner's Emerging Market Quadrant for AI Application Security, bundling AI DSPM, AI pen-testing and a runtime AI Gateway. Securonix launched Advanced Behavioral Analytics (AEBA) on top of its ISO 42001-certified AI Management System. The 'AI security suite' is becoming the default go-to-market for established DLP/SIEM vendors.",
            action="When reviewing AI-security budget, compare a platform play (Varonis Atlas) against best-of-breed point tools (Harmonic, Pluto, Capsule) before committing. Owning team: data-security + appsec. Priority: High.",
            tag="AI DLP / suite \u00b7 High",
        ),
        dict(
            headline="Agent runtime & MCP-governance startups cluster tightly: Harmonic ($50M B), Pluto ($42M), Aurascape, Capsule all raised or emerged.",
            body="A dense cohort of agent-runtime/DLP startups surfaced: Harmonic Security ($50M Series B, Cisco/Anthropic/Perplexity logos), Pluto Security ($42M, 30+ enterprise customers), Capsule Security (SOC2 + NVIDIA partnership), Aurascape (MCP Zero-Bypass Gateway), plus Hilt's kernel-level GNN DLP and Kontext/Outerlimit.",
            action="If you run agentic workflows, add 'agent runtime governance' as its own evaluation track alongside human-facing DLP — the mechanisms (task-awareness, tool-call verification, kernel data tracing) are distinct. Owning team: AI-governance. Priority: Med.",
            tag="Agent runtime \u00b7 Med",
        ),
        dict(
            headline="Thirteen previously-tracked firms were restored to the catalogue after a data-loss repair.",
            body="Reco ($140M, AT&T Ventures), Armadin, HelmGuard, Capsule Security, Aurascape, Veria Labs and others were re-added after being dropped in prior catalogue rebuilds. No new acquisitions were verified this cycle; this is a data-integrity correction rather than fresh market news.",
            action="No new action — but note the corrected orgCount baseline (343 to 369) for quarter-over-quarter movement tracking.",
            tag="Data integrity \u00b7 \u2014",
        ),
    ],
    topRecommendations=[
        dict(
            name="Armadin",
            role="Autonomous offensive security (agentic swarm pentest)",
            action="Connect with",
            domain="Offensive security + SOC",
            priority="High",
            body="Kevin Mandia's always-on agentic swarm platform — $255.5M Series B at ~$2.5B (a16z + Accel), ~$445M total. Verified multi-stage exploit chaining constrained to target scope. The most capitalised offensive-AI bet in the market.",
            question="What guardrails bound your swarms to authorized scope during continuous autonomous exploitation, and what false-positive / containment guarantees can you demonstrate on production assets?",
        ),
        dict(
            name="NVIDIA Open Agent Safety Platform",
            role="Agent runtime governance (OpenShell + Sentry, DPU enforcement)",
            action="Explore / pilot",
            domain="AI-governance + infra-security",
            priority="High",
            body="OpenShell (open runtime boundary) plus Sentry (in-silicon millisecond quarantine on BlueField-4 DPUs) with 100+ partners including Salesforce. Represents hardware-level agent enforcement rather than SaaS-side controls.",
            question="What is the pilot path for OpenShell on our current CPU/DPU fleet, and how does Sentry's quarantine decision speed and agent-identity attestation compare to our existing runtime controls?",
        ),
        dict(
            name="Varonis Atlas",
            role="AI security platform (DSPM + AI pen-test + gateway)",
            action="Connect with",
            domain="Data security + appsec",
            priority="High",
            body="GA platform named a Gartner EMQ Pace Setter for AI Application Security. Combines AI inventory/shadow-AI discovery, AI pen-testing, and a runtime AI Gateway with DSPM across training repos and agent permission scopes.",
            question="Where does Atlas stop and your existing DSPM ends — specifically how does it cover agent permission scopes and non-human identities across cloud and on-prem estates?",
        ),
    ],
    clusterLeaders=[
        ["Control-plane", "NVIDIA Open Agent Safety Platform \u25b2", "Onyx Security; Straiker; Aurascape (MCP governance); Capsule Security as runtime alt"],
        ["SOC", "Mate Security \u25b2", "Vega; Dropzone; Securonix ABA; Stellar Cyber \u25b2 for mid-market XDR"],
        ["IAM", "Offroad \u25b2", "Oasis Security; Okta Auth0 AI; Reco for agent identity/access"],
        ["Endpoint", "Pluto Security \u25b2", "Deep Instinct; Bloom Security; Bumblebee"],
        ["Offensive", "Armadin \u25b2", "Gray Swan AI; Hadrian; Tencent AI-Infra-Guard (OSS); CodeWall"],
        ["AppSec/MCP", "Protect AI", "Seal Security; Hidden Layer; OWASP Agentic Skills Top 10 \u25b2"],
        ["Email/Social", "Avanan AI", "Abnormal-adjacent: DataDome AI, SlashNext AI; Apate \u25b2 for scam intel"],
        ["GRC", "OneTrust AI", "Vanta AI; HelmGuard \u25b2 for agentic GRC"],
        ["DLP", "Varonis Atlas \u25b2", "Harmonic Security \u25b2; Nightfall AI; Hilt \u25b2 (kernel GNN)"],
        ["Visibility", "Recorded Future AI", "Mandiant AI; Bitsight AI"],
        ["Cloud", "Wiz AI Security", "Palo Alto Prisma Cloud AI; Upwind"],
        ["Services", "Accenture Cyber.ai", "Deloitte Cyber AI; PwC Cyber AI"],
        ["Emerging", "DataTribe", "Dream"],
    ],
    movements=dict(
        newCount=26,
        grewFrom=343,
        grewTo=369,
        newClusters=[],
        acquisition="No verified acquisitions this cycle. Thirteen of the 26 additions are previously-tracked firms restored to the catalogue after a data-loss repair (Reco, Armadin, HelmGuard, Capsule Security, Aurascape, Veria Labs, Fleuret AI, Airia, SpiderSilk, CyberSentriq, Hilt, BeeSafe AI, OWASP Agentic Skills Top 10) — a data-integrity correction, not fresh market news.",
        tierHighlights=[
            "Armadin (Redwood City, CA) \u2192 leader / T1 \u2014 $255.5M Series B (a16z + Accel) at $2.5B+, ~$445M total; one of the largest agentic-security raises ever",
            "NVIDIA Open Agent Safety Platform (Santa Clara, CA) \u2192 leader / T1 \u2014 new; agent governance moving into hardware (OpenShell + DPU-based Sentry)",
            "Varonis Atlas (New York, NY) \u2192 leader / T1 \u2014 GA; Gartner EMQ Pace Setter for AI Application Security",
            "Reco (Tel Aviv, Israel) \u2192 leader / T1 \u2014 restored; $55M strategic (AT&T Ventures) to $140M; AT&T is investor + customer",
            "Harmonic Security (London, UK) \u2192 leader / T1 \u2014 new; $50M Series B, logos Cisco/Anthropic/Perplexity",
            "Pluto Security (Tel Aviv, Israel) \u2192 leader / T1 \u2014 new; $42M, 30+ enterprise customers ($2M ARR in 6 months)",
        ],
        t3Flags=[
            "OpenLeash (solo, T3) \u2014 SecurityWeek feature only; no funding/customers disclosed",
            "Airia (unknown, T3) \u2014 minimal public details; marketing signal only",
            "Kontext (unknown, T3) \u2014 limited public detail; free tier only",
            "Outerlimit (unknown, T3) \u2014 limited public detail; marketing signal only",
        ],
        context="26 net-new orgs (343 \u2192 369); 13 of them are fresher net-new findings this week and 13 are restored firms re-added after a catalogue data-loss repair. Agent runtime governance was the dominant theme (NVIDIA Open Agent Safety Platform, Harmonic, Pluto, Capsule, Aurascape, Kontext, Outerlimit, OpenLeash). Offensive AI added five names (Armadin, Fleuret AI, CodeWall, Veria Labs, Tencent AI-Infra-Guard). Enterprise incumbents formalised AI suites (Varonis Atlas, Securonix ABA, Mozilla Firefox Enterprise). No cluster moves or acquisitions this cycle.",
    ),
    geo="Tel Aviv deepens its lead as the agent-runtime node: Pluto Security, Capsule Security, Reco and SpiderSilk are HQ Tel Aviv (with Pluto multi-HQ US). The Bay Area adds the hardware signal — NVIDIA (Santa Clara), Armadin (Redwood City), Aurascape (Santa Clara), plus BeeSafe AI, Veria Labs and Mozilla (San Francisco). The US East Coast adds Varonis (New York) and Hilt (Chattanooga, TN). London is the European agent-runtime hub (Harmonic Security, CodeWall, HelmGuard), with Fleuret AI in Paris. Asia-Pacific adds Tencent AI-Infra-Guard (Shenzhen), Zaperon (Delhi) and Apate (Sydney). Securonix is Plano, TX. Seven firms list no verifiable HQ (OpenLeash, Airia, Kontext, Outerlimit, SpiderSilk-adjacent unknowns).",
)

out = dict(meta=meta, clusters=clusters)
json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
print(f"\nWrote {OUT}: orgCount={total}, clusters={len(clusters)}, newCount=26")