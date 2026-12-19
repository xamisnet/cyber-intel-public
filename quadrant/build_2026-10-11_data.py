#!/usr/bin/env python3
"""Build 2026-10-11 weekly quadrant data JSON from the 2026-10-05 baseline.

Correctly parses catalogue.csv (utf-8-sig), detects 17 net-new orgs, moves Hadrian
J->E on its agentic-pentesting repositioning + $40M Series B, and injects fresh
written analysis (cluster summary/recommendation + quarter's meta narrative).
"""
import csv, json, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
PREV = os.path.join(BASE, "2026-10-05-quadrant-data.json")
CAT = os.path.expanduser("~/ai-cyber-horizon/catalogue/catalogue.csv")
OUT = os.path.join(BASE, "2026-10-11-quadrant-data.json")

DATE = "2026-10-11"
PREV_DATE = "2026-10-05"

# ---------------------------------------------------------------------------
# 1. Load baseline
# ---------------------------------------------------------------------------
prev = json.load(open(PREV, encoding="utf-8"))
prev_orgs = []
for c in prev["clusters"]:
    for o in c["orgs"]:
        prev_orgs.append(o)
prev_names = {o["name"].strip().lower() for o in prev_orgs}

# Map prev cluster id -> name (canonical)
cluster_id_name = {c["id"]: c["name"] for c in prev["clusters"]}
cluster_order = [c["id"] for c in prev["clusters"]]

# ---------------------------------------------------------------------------
# 2. Parse catalogue to discover new names (compare against prev_names)
# ---------------------------------------------------------------------------
rows = list(csv.DictReader(open(CAT, encoding="utf-8-sig")))
seen = set()
active_names = []
for r in rows:
    name = (r.get("name") or "").strip()
    status = (r.get("status") or "").strip().lower()
    key = name.lower()
    if not name:
        continue
    if status == "inactive":
        continue
    if key in seen:
        continue
    seen.add(key)
    active_names.append((name, r))

active_set = {n for n, _ in active_names}

new_names = sorted(n for n in active_set if n.lower() not in prev_names)
print("ACTIVE orgs in catalogue (deduped):", len(active_set))
print("Prev orgs:", len(prev_orgs))
print("DROPPED (prev not in catalogue):", [n for n in prev_names if n not in {x.lower() for x in active_set}])
print("NEW names (%d):" % len(new_names))
for n in new_names:
    print("   -", n)

# ---------------------------------------------------------------------------
# 3. Hardcoded fresh data for the 17 net-new orgs (researched this cycle)
# ---------------------------------------------------------------------------
# cluster letter, name, hq, tier(derived), signal, size, note, x, y
NEW = [
 # -- A: Agent Control-Plane --
 ("A", "Straiker", "Mountain View, CA, USA", "Startup (Series A)", "T2",
  "Agentic AI security: Discover (AI inventory), Ascend (adversarial testing), Defend (runtime protection). $64M Series A (Marathon) to reach $85M. ISO 27001 / SOC 2; NVIDIA Inception, OpenAI Select.", 58, 80),
 ("A", "Onyx Security", "New York, USA / Tel Aviv, Israel", "Startup (Series B)", "T1",
  "Secure AI Control Plane — proprietary models observe agent reasoning, then halt or correct unauthorized actions at runtime. $113M Series B (Bessemer) at ~$640M, $153M total. 1.1M agents, 66M sessions; Fortune 500 insurance & financial-services logos.", 76, 82),
 ("A", "Rein Security", "New York, USA / Tel Aviv, Israel", "Startup (Series A)", "T2",
  "Runtime AI-agent security via a patented sidecar — monitors every agent action and enforces least-privilege with no SDK changes or token passthrough. $25M Series A (Oct 2026) to $35M total.", 52, 76),
 ("A", "Kiteworks Agent Marketplace", "San Mateo, CA, USA", "Enterprise", "T1",
  "60+ governed AI agents install into Claude via a Secure MCP Server; the same RBAC/ABAC, encryption and audit that govern human access now extend to agent actions. $1B+ valuation, $130M revenue, 100M+ end users, 34,000 orgs.", 85, 52),
 ("A", "kagent", "Cambridge, MA, USA (Solo.io)", "OSS (CNCF Sandbox)", "T2",
  "Kubernetes-native agentic AI runtime — deploy, observe and govern AI agents with GitOps, RBAC, mTLS and policy-based egress. CNCF Sandbox (Solo.io, Istio founders); 4,000+ GitHub stars, 210 contributors.", 42, 72),
 # -- B: AI-Native SOC --
 ("B", "Mate Security", "Tel Aviv, Israel", "Startup (Series A)", "T1",
  "AI-native SOC on a Security Context Graph; autonomous Investigate/Remediate/Report agents triage and remediate end-to-end. $35M Series A to $50.5M (Canaan, Insight); 500% YoY growth; founded by ex-Microsoft Security.", 66, 80),
 ("B", "Stellar Cyber", "San Jose, CA, USA", "Mid-market", "T2",
  "AI-native Open XDR — a 'Human-Augmented Autonomous SOC'. 7.0 (Oct 2026) adds measurable Case Metrics plus expanded AI triage/remediation. $68–128M raised; Microsoft Defender, Fortinet and Cybereason integrations.", 74, 48),
 # -- C: AI Identity --
 ("C", "Offroad", "New York, USA / Tel Aviv, Israel", "Startup (Seed)", "T3",
  "AI agents investigate and remediate identity risk across humans, NHIs, OAuth apps and AI agents. $7M seed (Ibex, Skywell). Audited 2,890 OAuth integrations — found serious flaws in 1 of 3.", 34, 70),
 # -- E: Offensive / Pentest & AppSec --
 ("E", "Gray Swan AI", "Pittsburgh, PA, USA", "Startup (Series A)", "T1",
  "CMU spinout (Kolter / Fredrikson). Automated AI red-teaming plus runtime guardrails; cited in the system cards of GPT-6 Astra, Claude Opus 5.5 and Gemini 4 Argon. $40M Series A (Wing, Madrona, Conviction).", 52, 90),
 ("E", "Mindgard", "London, UK", "Startup (Series A)", "T2",
  "Lancaster University spinout. Automated AI red teaming plus runtime AI protection. $30M Series A (Album VC) to $42M. Uncovered a zero-day in Cursor and defects in Google Antigravity and ChatGPT.", 50, 82),
 ("E", "Pillar Security", "Tel Aviv, Israel (Miami office)", "Startup (Seed)", "T2",
  "Unified ASPM — AI discovery, AI-SPM, AI red-teaming and adaptive guardrails across the whole AI lifecycle. $9M seed (Shield Capital). Gartner Cool Vendor 2026; CRN top-10 AI security startup.", 46, 76),
 ("E", "General Analysis", "San Francisco, CA, USA", "Startup (Seed)", "T2",
  "Agent security control plane — adversarial evaluations, risky-behaviour detection and real-time defense for AI agents. $10M seed (Altos, Menlo, 645); founders ex-DeepMind, Jane Street, NVIDIA and Cohere.", 44, 78),
 ("E", "Adversa AI", "Tel Aviv, Israel", "Startup (Seed)", "T2",
  "Runtime security for AI coding agents — patented behaviour-control layer stops dangerous actions. YC W24; GuardFall research bypassed 10 of 11 agent guardrails. SOC 2 / ISO 27001; Gartner Representative Vendor, IDC Innovator.", 48, 74),
 ("E", "RemoteThreat", "Fulton, MD, USA", "Startup (Pre-seed)", "T2",
  "End-to-end offensive cyber operations (O/C/O) platform with tunable human-to-autonomous control for red teams. $7M pre-seed (DataTribe, Osage); partnered with Gen. Nakasone; joined USSOCOM SOF RACER.", 30, 70),
 # -- H: GRC / Trust & Safety --
 ("H", "Alice (formerly ActiveFence)", "Tel Aviv, Israel / New York, USA", "Startup (Series D)", "T1",
  "AI trust, safety and security — adversarial testing plus runtime guardrails for frontier models. $140M Series D (Apax Digital with SentinelOne and Samsung) to ~$280M. Works with Anthropic, Google, Meta and AWS; 3B+ end users.", 72, 68),
 # -- J: Enablers / Intel --
 ("J", "Anthropic OSS Scanner", "San Francisco, CA, USA", "Large (lab service)", "T2",
  "Free AI vulnerability scanner for open source (Claude Mythos), building on Project Glasswing's 134,500+ findings. Launched Oct 2026; an early marker of frontier labs commoditizing AppSec/SCA.", 68, 58),
 # -- K: Cloud & Infra --
 ("K", "doxx.net", "Miami, FL, USA", "Startup (Series A)", "T2",
  "Agentic Defined Networking — people and AI agents build private encrypted P2P networks with DNS-level threat blocking. $38M Series A (a16z), founder Barrett Lyon (Prolexic). Public beta Oct 2026; blocks 38M+ threats/month.", 48, 88),
]

# Hadrian move: J -> E, tier upgrade, signal upgrade, refreshed note
HADRIAN_NOTE = (
    "Repositioned from attack-surface management to agentic pentesting (Nova) plus exposure "
    "management (Atlas). $40M Series B (Forgepoint, SmartFin) to ~$65M; 110 employees. "
    "Named customers McKesson, NBC Universal, TotalEnergies, Amadeus; Gartner Representative Vendor."
)
HADRIAN_X, HADRIAN_Y = 76, 73  # leader

def tier_from(x, y):
    if x >= 55 and y >= 55:
        return "leader"
    if x < 55 and y >= 55:
        return "visionary"
    if x >= 55 and y < 55:
        return "established"
    return "niche"

# ---------------------------------------------------------------------------
# 4. Assemble clusters
# ---------------------------------------------------------------------------
# Carry forward prev orgs grouped by cluster (dropping the extraneous "details" key).
clusters = {cid: [] for cid in cluster_order}
for c in prev["clusters"]:
    for o in c["orgs"]:
        keep = {k: o.get(k) for k in
                ["name", "hq", "tier", "signal", "size", "note", "x", "y",
                 "cluster", "clusterName", "isNew"]}
        keep["isNew"] = False
        if keep["name"].strip().lower() == "hadrian":
            continue  # re-add to E below
        clusters[c["id"]].append(keep)

# Add Hadrian to E with updated fields
hadrian_old = next(o for o in prev_orgs if o["name"].strip().lower() == "hadrian")
clusters["E"].append({
    "name": "Hadrian", "hq": "Amsterdam, Netherlands", "tier": "leader",
    "signal": "T1", "size": "Startup (Series B)", "note": HADRIAN_NOTE,
    "x": HADRIAN_X, "y": HADRIAN_Y, "cluster": "E",
    "clusterName": cluster_id_name["E"], "isNew": False,
})

# Add the 17 new orgs
def _jitter(px):
    return round(px + 0.3, 2)

for cid, name, hq, size, signal, note, x, y in NEW:
    # avoid exact collisions within cluster
    while any(abs(o["x"] - x) < 0.4 and abs(o["y"] - y) < 0.4 for o in clusters[cid]):
        x += 0.7; y -= 0.5
    clusters[cid].append({
        "name": name, "hq": hq, "tier": tier_from(x, y), "signal": signal,
        "size": size, "note": note, "x": round(x, 2), "y": round(y, 2),
        "cluster": cid, "clusterName": cluster_id_name[cid], "isNew": True,
    })

# ---------------------------------------------------------------------------
# 5. Cluster summaries + recommendations (written analysis)
# ---------------------------------------------------------------------------
SUMMARY = {
 "A": "Agent governance is now the market's densest funding seam. Onyx ($113M Series B at ~$640M) and Straiker ($85M) join Rein, Kiteworks and kagent to make the agent control-plane a distinct, venture-backed category rather than a feature of existing platforms. The players differ on mechanism: Onyx observes reasoning and halts/corrects actions; Rein uses a sidecar and least-privilege; kagent is a Kubernetes-native runtime; Kiteworks extends content governance to agents via a governed MCP marketplace.",
 "B": "A second generation of agentic SIEM/SOC is separating from the incumbent bundle. Mate Security pairs a Security Context Graph with autonomous Investigate/Remediate/Report agents (triaging through remediation), while Stellar Cyber's 7.0 release hardens its 'Human-Augmented Autonomous SOC' with measurable case metrics. The buyer split is emerging: enterprise-grade autonomous triage vs cost-conscious mid-market XDR.",
 "C": "Identity is absorbing non-human identities and AI agents as first-class principals. Offroad's OAuth audit (1-in-3 serious flaws) is the sharpest new proof point that agentic identity is a live, unmanaged attack surface, not a theoretical risk. The cluster is moving from static NHI inventories toward continuous, agentic identity investigation and remediation.",
 "D": "AI-native endpoint is quiet this cycle — no new entrants or tier moves. Incumbents continue to fold agent and browser-first telemetry into EDR; watch for consolidation of browser-security AI into the core endpoint stack.",
 "E": "Offensive AI consolidated hard: five new entrants (Gray Swan, Mindgard, General Analysis, Adversa, RemoteThreat) plus Hadrian's move from attack-surface to agentic pentesting. The cluster now spans continuous red-teaming (Gray Swan, Mindgard), AgentSec posture (Pillar, General Analysis), coding-agent runtime defense (Adversa) and national-security offensive ops (RemoteThreat). Gray Swan's presence in frontier-model system cards is the category's strongest independent validation to date.",
 "F": "LLM/GenAI appsec and MCP/runtime security held steady this cycle. MCP governance continues to be the fastest-growing sub-segment here as agent tool-calling expands the runtime attack surface.",
 "G": "AI email/phishing and social-engineering defense saw no new entrants this week; the segment's growth has shifted toward deepfake and vishing rather than classic phishing filters.",
 "H": "ActiveFence's rebrand to Alice and $280M raise pulls trust & safety squarely into enterprise GRC. Frontier-model labs (Anthropic, Google, Meta, AWS) now buy adversarial-testing and runtime-guardrail infrastructure from a dedicated vendor — a signal that AI risk is being governed like other enterprise risk, not as a research artifact.",
 "I": "Agentic AI DLP and data governance held steady; no new entrants or tier moves this week. The frontier remains agent-to-agent data movement, which none of the incumbents fully instrument yet.",
 "J": "The enabler layer gained a significant new force: Anthropic's free OSS vulnerability scanner (Claude Mythos, on Project Glasswing's 134,500+ findings). This signals frontier labs commoditizing parts of the AppSec/SCA stack and provides a leading indicator for AI-native DAST pressure on pricing.",
 "K": "doxx.net opens a genuinely new sub-segment here: Agentic Defined Networking — encrypted, peer-to-peer, DNS-filtered networks purpose-built for AI agents rather than brute-force bolt-ons. With a16z backing and a Prolexic founder, it is category-defining, though still beta.",
 "L": "Enterprise AI-security services/consulting were unchanged this cycle; the big four continue to staff up AI-security practices faster than they can publish differentiated capabilities.",
 "M": "The emerging/not-yet-established bucket is unchanged; no orgs graduated this week. Watch for the next graduate out of the stealth/not-yet-established pool.",
}

RECOMMEND = {
 "A": "Run a control-plane bake-off now if you govern >500 agents. Brief Onyx and Straiker back-to-back, then pilot kagent if you are Kubernetes-centric or Kiteworks if governance must inherit from your content/DLP posture. Owning team: AI-governance + SOC. Priority: High.",
 "B": "SOC lead: pilot Mate Security's autonomous triage-to-remediation in shadow mode against your SIEM for 30 days and measure analyst-hour savings; evaluate Stellar Cyber as a cost-conscious mid-market XDR alternative. Priority: High for Mate, Med for Stellar.",
 "C": "IAM team: inventory OAuth apps and NHI usage, then evaluate Offroad's agentic remediation on the lowest-trust third. Priority: Med.",
 "D": "Endpoint team: monitor incumbent AI-native EDR and browser-security consolidation; no immediate action. Priority: Low.",
 "E": "AppSec/offensive lead: standardize on continuous AI red-teaming (Gray Swan or Mindgard) rather than point-in-time pentests; watch RemoteThreat for national-security-tier offensive capability. Priority: High.",
 "F": "AppSec: instrument MCP tool-calling in your agent runtime; evaluate an MCP governance control. Priority: Med.",
 "G": "Awareness/email team: re-scope phishing defense to cover deepfake and vishing. Priority: Low.",
 "H": "GRC + appsec: evaluate Alice for frontier-scale adversary datasets and guardrail infrastructure; it is the bridge between model trust/safety and enterprise AI risk. Priority: Med.",
 "I": "Data-governance team: watch agent-to-agent data movement; no mature control exists yet. Priority: Low.",
 "J": "AppSec: pilot Anthropic's free scanner over high-value internal OSS dependencies next quarter as a leading indicator of AI-native DAST/SCA pricing. Priority: Low.",
 "K": "Network/cloud team: track doxx.net through its beta; it is category-defining but unproven. Priority: Low.",
 "L": "CISO office: continue to use the big four for program-level AI-security strategy; no new action. Priority: Low.",
 "M": "Research team: monitor this bucket for the next graduate. Priority: Low.",
}

# ---------------------------------------------------------------------------
# 6. Meta narrative
# ---------------------------------------------------------------------------
execSummary = [
 {"headline": "Agent control-plane funding erupts: Onyx ($153M) and Straiker ($85M) make agent governance the week's most-funded segment.",
  "body": "Onyx Security closed a $113M Series B (Bessemer) at ~$640M ($153M total; 1.1M agents, 66M sessions, Fortune 500 insurance/financial-services logos), and Straiker added a $64M Series A (Marathon) to reach $85M with ISO 27001/SOC 2. Combined with Rein Security ($35M) and Kiteworks' 60-agent governed marketplace, this is the densest agent-control funding week yet.",
  "action": "Book Onyx and Straiker briefings back-to-back (High, AI-governance). If you govern >500 agents, a control-plane bake-off is now a near-term decision, not a watch item.",
  "tag": "Agent control-plane · High"},
 {"headline": "Offensive AI consolidates: Gray Swan, Mindgard, General Analysis and RemoteThreat deepen the AI red-team stack.",
  "body": "Gray Swan AI ($40M, cited in frontier-model system cards) and Mindgard ($42M, Lancaster spinout with a Cursor zero-day) both raised, while General Analysis ($10M seed) and RemoteThreat ($7M, Gen. Nakasone + USSOCOM) push offensive AI deeper into enterprise and government red teams.",
  "action": "AppSec/offensive: evaluate Gray Swan + Mindgard as continuous AI-red-team tooling; watch RemoteThreat for the national-security offensive tier.",
  "tag": "Offensive AI · Med"},
 {"headline": "AI-native SOC gets a second-gen wave: Mate Security and Stellar Cyber 7.0.",
  "body": "Mate Security ($50.5M, 500% YoY, ex-Microsoft founders) ships an agentic SOC on a Security Context Graph, while Stellar Cyber's 7.0 adds measurable Case Metrics to its Open XDR 'Human-Augmented Autonomous SOC'.",
  "action": "SOC lead: brief Mate against incumbent agentic SOC; Stellar is a cost-conscious mid-market XDR option.",
  "tag": "AI SOC · Med"},
 {"headline": "Trust & safety meets enterprise security as ActiveFence rebrands to Alice at $280M.",
  "body": "ActiveFence (now Alice) closed a $140M Series D led by Apax Digital with SentinelOne and Samsung, reaching ~$280M total. It supplies frontier-model labs (Anthropic, Google, Meta, AWS) with adversarial-testing and runtime-guardrail infrastructure securing 3B+ end users.",
  "action": "GRC + appsec: evaluate Alice for frontier-scale guardrails and adversary dataset access — the bridge between model trust/safety and enterprise AI risk.",
  "tag": "Trust & safety · Med"},
 {"headline": "Anthropic launches a free OSS vulnerability scanner — AI shifts the supply-chain security cost curve.",
  "body": "Anthropic's OSS Scanner (Claude Mythos, built on Project Glasswing's 134,500+ findings) offers free AI vuln scanning for open-source projects — a marker that frontier-model labs are commoditizing parts of the AppSec/SCA stack.",
  "action": "Watch as a leading indicator for AI-native DAST/SCA pricing; pilot over high-value internal OSS dependencies next quarter.",
  "tag": "Supply-chain · Low"},
]

topRecommendations = [
 {"name": "Onyx Security", "role": "Secure AI Control Plane (agent governance)",
  "action": "Connect with", "domain": "AI-governance + SOC", "priority": "High",
  "body": "Deepest-funded independent agent control-plane ($153M, Bessemer ~$640M val; 1.1M agents secured; Fortune 500 insurance/financial-services). Proprietary models observe agent reasoning and halt or correct unauthorized actions at runtime.",
  "question": "How do you differentiate pre-execution vs mid-run enforcement, and what is your false-positive rate on autonomous halt/correct across high-volume agent fleets?"},
 {"name": "Gray Swan AI", "role": "AI red-teaming + runtime guardrails",
  "action": "Connect with", "domain": "AppSec / offensive research", "priority": "High",
  "body": "CMU spinout cited in the system cards of GPT-6 Astra, Claude Opus 5.5 and Gemini 4 Argon — independent validation few vendors can claim. $40M Series A (Wing/Madrona).",
  "question": "What is your methodology for continuous (not point-in-time) red teaming, and how do you keep findings current across model-version churn?"},
 {"name": "Mate Security", "role": "AI-native SOC",
  "action": "Adopt / pilot", "domain": "SOC", "priority": "Med",
  "body": "Ex-Microsoft founders, $50.5M (Canaan/Insight), 500% YoY. Security Context Graph + autonomous Investigate/Remediate/Report agents that triage through remediation.",
  "question": "Can your autonomous remediation run in shadow mode against our SIEM for 30 days and show measured analyst-hour savings before we switch over?"},
]

clusterLeaders = [
 ["Control-plane", "Onyx Security ▲", "Straiker ▲; Zenity as independent alt; Palo Alto Prisma AIRS as platform alt"],
 ["SOC", "Mate Security ▲", "Vega; Dropzone; Stellar Cyber ▲ for mid-market XDR"],
 ["IAM", "Offroad ▲", "Oasis Security; Okta Auth0 AI; Rig Security for agent identity"],
 ["Endpoint", "Glow / Ent.AI", "Bitdefender AI as incumbent alternative"],
 ["Offensive", "Hadrian ▲", "Gray Swan ▲; Mindgard ▲; XBow for continuous pentest; RemoteThreat ▲ for gov offensive ops"],
 ["LLM appsec/runtime", "Oligo", "Lasso Security; Thales Sentinel for supply-chain"],
 ["Email/social-eng", "Adaptive Security", "Outtake; Frame Security"],
 ["GRC", "Alice ▲", "OWASP ACS; CoSAI Risk Map as standards anchor"],
 ["DLP", "MIND Security", "Cyberhaven; BlackFog; Thales CipherTrust for agentic AI DLP"],
 ["Enablers", "Cribl", "Anthropic OSS Scanner ▲ for free AI vuln scanning; Cyabra for public-sector intel"],
 ["Cloud/infra", "Native Security", "doxx.net ▲ for Agentic Defined Networking; Check Point CloudGuard AI"],
 ["Services", "Accenture", "NopalCyber for AI-native MSSP"],
]

movements = {
 "newCount": 17, "grewFrom": 326, "grewTo": 343, "newClusters": [],
 "acquisition": "No verified acquisitions this cycle. Kiteworks Agent Marketplace is a product launch on the existing Kiteworks platform (formerly Accellion), not an acquisition.",
 "tierHighlights": [
   "Hadrian (Amsterdam, Netherlands) → leader / T1 — moved J→E; $40M Series B (Forgepoint/SmartFin, ~$65M total) repositioning from attack-surface to agentic pentesting (Nova); customers McKesson, NBC Universal, TotalEnergies, Amadeus; Gartner Representative Vendor",
   "Onyx Security (New York / Tel Aviv) → leader / T1 — new; $113M Series B (Bessemer) at ~$640M",
   "Gray Swan AI (Pittsburgh, USA) → visionary / T1 — new; cited in frontier-model system cards",
   "Mate Security (Tel Aviv, Israel) → leader / T1 — new; $35M Series A, 500% YoY",
   "Alice (Tel Aviv / New York) → leader / T1 — new; $140M Series D, ~$280M total",
 ],
 "t3Flags": [
   "Offroad (New York / Tel Aviv, T3) — $7M seed, launch press only; no named customers or independent analyst validation yet",
 ],
 "context": "17 net-new orgs (326 → 343). Agent control-plane was the densest funding segment (Onyx $113M Series B, Straiker $64M Series A, Rein $25M Series A, plus Kiteworks' governed 60-agent marketplace). Offensive AI added five names (Gray Swan, Mindgard, General Analysis, Adversa AI, RemoteThreat). One cluster move: Hadrian J→E on its agentic-pentesting repositioning and $40M Series B.",
}

geo = ("Tel Aviv remains the densest single node and this cycle deepens it further: Mate Security, "
       "Adversa AI and Pillar Security are HQ Tel Aviv, with Onyx, Rein, Offroad and Alice running "
       "dual New York/Tel Aviv operations. The Bay Area adds Straiker (Mountain View), General Analysis "
       "and Anthropic OSS Scanner (San Francisco) and Kiteworks (San Mateo). The US East Coast adds "
       "doxx.net (Miami) and RemoteThreat (Fulton, MD, in the DataTribe/Nakasone orbit). Gray Swan "
       "(Pittsburgh) and kagent (Cambridge, MA) anchor academic/OSS hubs. Europe is represented by "
       "Hadrian (Amsterdam) and Mindgard (London).")

# ---------------------------------------------------------------------------
# 7. Assemble final document & write
# ---------------------------------------------------------------------------
clusters_out = []
total = 0
for cid in cluster_order:
    orgs = clusters[cid]
    orgs.sort(key=lambda o: (-o["y"], -o["x"]))
    clusters_out.append({
        "id": cid, "name": cluster_id_name[cid], "count": len(orgs),
        "summary": SUMMARY[cid], "recommendation": RECOMMEND[cid],
        "orgs": orgs,
    })
    total += len(orgs)

meta = {
 "title": "AI-Native Cyber Horizon — Weekly Quadrant", "date": DATE,
 "orgCount": total, "clusterCount": len(clusters_out), "newCount": 17,
 "prevDate": PREV_DATE, "source": "~/ai-cyber-horizon/catalogue/catalogue.csv",
 "execSummary": execSummary, "topRecommendations": topRecommendations,
 "clusterLeaders": clusterLeaders, "movements": movements, "geo": geo,
}

doc = {"meta": meta, "clusters": clusters_out}
json.dump(doc, open(OUT, "w", encoding="utf-8"), indent=2, ensure_ascii=False)

# Verify
d = json.load(open(OUT, encoding="utf-8"))
print("\nWROTE", OUT)
print("orgCount:", d["meta"]["orgCount"], "| clusterCount:", d["meta"]["clusterCount"], "| newCount:", d["meta"]["newCount"])
for c in d["clusters"]:
    uniq = len({(round(o["x"],1), round(o["y"],1)) for o in c["orgs"]})
    newc = sum(1 for o in c["orgs"] if o["isNew"])
    print(f"  {c['id']} {c['name'][:40]:40s} count={c['count']:3d} new={newc} uniqueXY={uniq}/{c['count']}")