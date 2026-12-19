#!/usr/bin/env python3
"""Build the 2026-12-13 weekly quadrant data JSON from the prior (2026-12-12) report.

Adds 4 net-new orgs (2026-12-13 daily scan): Method Security, KonaSense,
Crimson Ray (Cisco/Splunk acquisition), Isomorph.
"""
import json
import random

PREV = "/home/csimax/ai-cyber-horizon/reports/2026-12-12-quadrant-data.json"
OUT = "/home/csimax/ai-cyber-horizon/reports/2026-12-13-quadrant-data.json"

d = json.load(open(PREV, encoding="utf-8"))

CN = {
    "A": "Agent Control-Plane / Agent Security Platform",
    "E": "AI Offensive / Continuous Pentest & AppSec",
    "F": "LLM/GenAI AppSec, MCP & AI Runtime Security",
    "H": "AI GRC / Human-Risk / Trust & Safety / Controls",
}

NEW = [
    dict(name="Method Security", hq="Washington, DC, USA", tier="leader", signal="T1",
         size="Startup (Series B)", x=84.0, y=76.0, cluster="E", clusterName=CN["E"],
         isNew=True,
         note=("Offensive AI / autonomous red teaming: a 'cyber mission system' combining offensive AI models, "
               "agentic workflows and defense tooling that stress-tests production systems, identifies security "
               "defects and validates resilience at AI speed rather than human scale. Washington, DC (NYC + DC "
               "offices); founded 2023 by Sam Jones (CEO, ex-USAF cyber operator, ex-Palantir), Sean Hacker (CTO, "
               "ex-NSA capability developer, ex-Palantir), Daniel Kelly (President, ex-Palantir). $140M Series B led "
               "by Elad Gil + Thrive Capital (Dec 3 2026) at $1.4B valuation, with General Catalyst, a16z, Blackstone; "
               "total ~$200M+. FedRAMP High certified; named customers US Space Force, US Cyber Command, Fortune 500. "
               "Signal T1 (WSJ exclusive; SecurityWeek; named US Gov logos; $1.4B valuation; ex-Palantir/NSA/USAF "
               "pedigree).")),
    dict(name="Crimson Ray (Cisco/Splunk)", hq="Unknown (stealth; likely San Francisco Bay Area)", tier="established",
         signal="T2", size="Enterprise (acquired startup)", x=76.0, y=56.0, cluster="A", clusterName=CN["A"],
         isNew=True,
         note=("AI agent security startup acquired by Cisco (Dec 10 2026) and folded into the Splunk business unit to "
               "build 'human-governed agentic operations' — Cisco's fourth AI-security acquisition of 2026 (after "
               "Galileo Technologies, Widefield Security, Astrix Security), all marked for Splunk platform integration. "
               "HQ unknown (stealth); founded June 2026 by Amol Kabe, Adityashankar Kini, Karim Fanous (engineering "
               "veterans from Google, Microsoft, Netskope). No product publicly launched during 6-month stealth. "
               "Signal T2 (Cisco/Splunk acquisition via Kamal Hathi SVP; CRN/SDxCentral/CXOToday coverage; "
               "Google/Microsoft/Netskope pedigree; but no independent product/revenue to evaluate).")),
    dict(name="KonaSense", hq="São Paulo, Brazil", tier="niche", signal="T2",
         size="Startup (seed)", x=28.0, y=58.0, cluster="H", clusterName=CN["H"],
         isNew=True,
         note=("AI governance & security platform that discovers where/how AI is used across the enterprise, enforces "
               "data-protection policies on AI interactions, blocks high-risk actions and records every interaction "
               "for audit — the policy/enforcement layer DLP and CASB don't cover for ChatGPT/Claude/Gemini/Copilot "
               "use. São Paulo, Brazil; founded by Cristiano Lincoln Mattos (CEO, founded Tempest Security Intelligence "
               "→ acquired by Embraer), CTO Felipe Zimmerle (created/led ModSecurity), CRO Ada Rosenfeld (ex-Tempest "
               "partner). $5M seed led by 14B with Google AI Futures Fund + Monashees (Dec 3 2026) + $1.3M pre-seed = "
               "$6.3M total. First Brazilian enterprise contracts signed. Signal T2 (Google AI Futures Fund; 14B/"
               "Monashees; serial-exit founder; ModSecurity creator as CTO; FinTech Global/Dealroom/RegTech Post "
               "coverage).")),
    dict(name="Isomorph", hq="San Francisco, CA, USA / Bengaluru, India", tier="niche", signal="T2",
         size="Startup (seed)", x=32.0, y=62.0, cluster="F", clusterName=CN["F"],
         isNew=True,
         note=("Secures employee-built AI applications: deployment security and access controls for apps employees "
               "build using AI coding tools / no-code-low-code AI app builders, preventing data leakage and "
               "unauthorized access in AI-generated apps deployed inside the company cloud without traditional "
               "security review. San Francisco + Bengaluru; founded by Saketh BSV (CEO, co-founded Perpule → acquired "
               "by Amazon for $14.7M) + Pranav Reddy (CTO, ex-Tencent/Visa/Ola). $3.5M seed led by RTP Global "
               "(Dec 2 2026). 10 enterprise customers incl. Shadowfax, Practo; 21 awarded US patents. Signal T2 (RTP "
               "Global; Amazon-exit founder; 10 named customers; TFN/Dealroom coverage; patents; early-stage).")),
]

# ---- Reset stale isNew flags carried from the prior report (only THIS cycle is new) ----
for _c in d["clusters"]:
    for _o in _c["orgs"]:
        _o["isNew"] = False

# ---- Insert new orgs into clusters ----
by_id = {c["id"]: c for c in d["clusters"]}
for org in NEW:
    by_id[org["cluster"]]["orgs"].append(org)

# ---- Updated cluster summaries / recommendations (changed clusters only) ----
SUMMARIES = {
    "A": (by_id["A"]["summary"] + " Crimson Ray (stealth, folded into Splunk) is Cisco's fourth AI-security "
          "acquisition of 2026 — alongside Galileo, Widefield and Astrix — and will build 'human-governed agentic "
          "operations' into the Splunk platform, confirming the control-plane/agent-security layer as a strategic "
          "acquisition target for the SIEM incumbents."),
    "E": (by_id["E"]["summary"] + " Method Security (Washington, DC, $140M Series B at $1.4B) enters as the "
          "best-funded and most government-credentialed autonomous red-teaming vendor yet — FedRAMP High, US Space "
          "Force and US Cyber Command logos, ex-Palantir/NSA/USAF founders — cementing offensive AI as a "
          "vendor-backed, enterprise-buyer category rather than a research frontier."),
    "F": (by_id["F"]["summary"] + " Isomorph (SF/Bengaluru, $3.5M RTP Global) secures the fast-growing shadow-AI "
          "surface of employee-built AI apps — adding deployment-security and access controls to no-code/low-code "
          "AI-app builders that bypass traditional AppSec review."),
    "H": (by_id["H"]["summary"] + " KonaSense (São Paulo, $6.3M, Google AI Futures Fund + 14B/Monashees) brings "
          "AI governance to Latin America — discovering employee AI use, enforcing data-protection policy on AI "
          "interactions and recording every exchange for audit, led by a serial-exit founder and the creator of "
          "ModSecurity."),
}
RECS = {
    "A": (by_id["A"]["recommendation"] + " Track Crimson Ray/Splunk — Cisco's four-agent-security-acquisition run "
          "signals the agentic-operations roadmap of one of the largest SIEM platforms; revisit when the product "
          "surfaces. Owning team: platform/SOC. Priority: Med."),
    "E": (by_id["E"]["recommendation"] + " Brief Method Security for continuous autonomous red-teaming against "
          "crown-jewel apps — FedRAMP High and US Cyber Command validation de-risk it for regulated-enterprise "
          "adoption. Owning team: red team + appsec. Priority: High."),
    "F": (by_id["F"]["recommendation"] + " Shortlist Isomorph if shadow AI apps are multiplying (employees shipping "
          "no-code AI tooling on internal data); enforce access controls at deployment. Owning team: appsec + "
          "platform. Priority: Med."),
    "H": (by_id["H"]["recommendation"] + " Watch KonaSense as the first Google-backed AI-governance play — and the "
          "obvious pick for any LatAm-linked deployment; its AI-interaction policy layer fills a DLP/CASB blind spot. "
          "Owning team: GRC + data governance. Priority: Med."),
}
for c in d["clusters"]:
    if c["id"] in SUMMARIES:
        c["summary"] = SUMMARIES[c["id"]]
        c["recommendation"] = RECS[c["id"]]
    c["count"] = len(c["orgs"])

# ---- Per-cluster coordinate collision resolution ----
random.seed(20261213)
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
    "date": "2026-12-13",
    "orgCount": sum(len(c["orgs"]) for c in d["clusters"]),
    "clusterCount": len(d["clusters"]),
    "newCount": len(NEW),
    "prevDate": "2026-12-12",
    "source": "~/ai-cyber-horizon/catalogue/catalogue.csv",
    "execSummary": [
        {
            "headline": "Autonomous offensive AI hits a $1.4B valuation — Method Security raises $140M Series B.",
            "body": "Method Security (Washington DC; ex-Palantir/NSA/USAF founders) raised a $140M Series B led by Elad Gil + Thrive Capital at a $1.4B valuation, with General Catalyst, a16z and Blackstone participating — FedRAMP High, US Space Force and US Cyber Command logos. Offensive AI has moved from research demo to a government-validated, vendor-backed enterprise category.",
            "action": "Brief Method Security this week for continuous autonomous red-teaming; its Federal validation de-risks regulated-enterprise adoption.",
            "tag": "Offensive AI · High",
        },
        {
            "headline": "Cisco/Splunk doubles down on agent security — Crimson Ray is the 4th AI-security acquisition of 2026.",
            "body": "Cisco acquired stealth startup Crimson Ray (Dec 10) and folded it into Splunk to build 'human-governed agentic operations' — following Galileo Technologies, Widefield Security and Astrix Security, all marked for Splunk integration. The SIEM incumbents are buying, not building, their agent-control-plane layer.",
            "action": "Track Splunk's agentic-operations roadmap; it will shift SOC tooling decisions toward human-governed agent orchestration.",
            "tag": "Agent control-plane · Med",
        },
        {
            "headline": "AI governance goes global — KonaSense raises $6.3M with Google AI Futures Fund for Latin America.",
            "body": "KonaSense (São Paulo) — led by a serial-exit founder and the creator of ModSecurity — raised $5M (14B, Google AI Futures Fund, Monashees) to discover employee AI use, enforce data-protection policy on AI interactions and record every exchange for audit, filling the DLP/CASB blind spot for ChatGPT/Claude/Copilot usage.",
            "action": "Watch KonaSense as the first Google-backed AI-governance play — and the default for any LatAm-linked deployment.",
            "tag": "AI GRC · Med",
        },
        {
            "headline": "Shadow-AI appsec forms — Isomorph ($3.5M RTP Global) secures employee-built AI apps.",
            "body": "Isomorph (SF/Bengaluru; Amazon-exit founder) adds deployment-security and access controls to the apps employees build with AI coding and no-code/low-code tools — 10 customers (Shadowfax, Practo) and 21 US patents. A new attack surface (AI-generated internal apps) is getting dedicated defenses.",
            "action": "Shortlist Isomorph if shadow AI apps are multiplying on internal data; enforce access controls at deployment.",
            "tag": "AI appsec · Med",
        },
    ],
    "topRecommendations": [
        {
            "name": "Method Security",
            "role": "Autonomous offensive AI / continuous red teaming",
            "action": "Connect with / pilot",
            "domain": "Red team + AppSec",
            "priority": "High",
            "body": "T1 (WSJ exclusive, SecurityWeek); $140M Series B at $1.4B (Elad Gil, Thrive, General Catalyst, a16z, Blackstone); FedRAMP High; US Space Force + US Cyber Command logos; ex-Palantir/NSA/USAF founders. Continuous autonomous red-teaming against production systems at AI speed, with the strongest government-credentialing of any offensive-AI vendor to date.",
            "question": "How does Method's autonomous red-teaming coverage and exploit-validity compare to our quarterly human pentest, and what does FedRAMP High + US Cyber Command deployment tell us about production hardening and data handling?",
        },
        {
            "name": "Crimson Ray (Cisco/Splunk)",
            "role": "Agent security acquisition steering Splunk's agentic-operations roadmap",
            "action": "Explore / watch",
            "domain": "Platform + SOC",
            "priority": "Med",
            "body": "Cisco's fourth AI-security acquisition of 2026 (after Galileo, Widefield, Astrix), folded into Splunk to build 'human-governed agentic operations'. No public product yet, but it signals where Splunk — one of the largest SIEM platforms — is heading and will affect SOC tooling decisions over the next 1-2 quarters.",
            "question": "What is Splunk's timeline for surfacing human-governed agentic operations, and how will the four 2026 AI-security acquisitions (Galileo, Widefield, Astrix, Crimson Ray) combine into a coherent agent-control-plane offering?",
        },
        {
            "name": "Isomorph",
            "role": "Shadow-AI application security (employee-built AI apps)",
            "action": "Explore / watch",
            "domain": "AppSec + platform",
            "priority": "Med",
            "body": "$3.5M RTP Global; Amazon-exit founder (Perpule → $14.7M); 10 enterprise customers (Shadowfax, Practo); 21 US patents. Secures the apps employees build with AI coding and no-code tools — deployment security and access controls a traditional AppSec review never sees, closing a growing shadow-AI gap.",
            "question": "Can Isomorph inventory and lock down the AI-generated internal apps already deployed in our cloud, and how does its access-control model map to our existing identity and deploy pipelines?",
        },
    ],
    "clusterLeaders": [
        ["Control-plane", "Akto",
         "Primary; Lyzr OpenController; Tenet; Fiddler AI; Sysdig AI Defense; Bay; WhiteMatter; AIR Security; Cisco Project Quarry; BeyondTrust AI Agent Security; Mitiga AI Agent Security; NVIDIA OpenShell; Dante Security; Polygraf AI; Crux Labs; Stacktrace; Formal; Mint Security; Kora Security; Crimson Ray (Cisco/Splunk) ▲"],
        ["SOC", "TENEX.AI",
         "Mave; Mate Security; Dropzone; Securonix ABA; Artemis Security; Daylight Security; Asymmetric Security; Cydelphi; BlinkOps (BlinkOS); BreachRx Rex Platform; Rival Security; Cotool; CYREBRO AI"],
        ["IAM", "Oak",
         "Oasis Security; Okta Auth0 AI; Reco; IDENTOS PolicyArc; Clutch Security; Infisical; Beltic; Saviynt Zuma; Mintive; Twine Security; aiQ; GrayPass; Imper.ai; Kong Token Vault; Ory Agent Security"],
        ["Endpoint", "Pluto Security",
         "Deep Instinct; Bloom Security; Sophos AI Defense; Traceforce; Swif.ai"],
        ["Offensive", "Armadin",
         "Method Security ▲; Novee Security; CyberAGI (SAFE); Gray Swan AI; Dreadnode; 0.security; Finite State; Terra Security; Xint (Theori); Cathedral; AISLE (Cohere Cyber); MindFort; Heal.dev; Cognition (Devin Red Teaming); August Cyber"],
        ["AppSec/MCP", "Protect AI",
         "Seal Security; Dam Secure; JFrog AI-SEC; ThreatModeler NexusAI; Arcjet; Shirudo (Cisco+OpenAI); Symbiotic Security; Skillland; Semgrep Agentic AppSec Platform; Isomorph ▲"],
        ["Email/Social", "Avanan AI",
         "DataDome AI; SlashNext AI; Apate for scam intel"],
        ["GRC", "Optro",
         "Zania; OneTrust AI; Vanta AI; Clearly AI; AIUC; Harbor; Guardrail Technologies; Narrative; Immersive Labs AI Security; KonaSense ▲"],
        ["DLP", "Varonis Atlas",
         "Harmonic Security; Nightfall AI; Hilt; Sentra; Matters.AI; Ray Security; Hardshell; Clam AI"],
        ["Visibility", "Recorded Future AI",
         "Mandiant AI; Bitsight AI; Osavul; Astelia"],
        ["Cloud", "Wiz AI Security",
         "Palo Alto Prisma Cloud AI; Upwind; Sweet Security; Copperhelm; Applied Compute (PANW); Ribon; Dreeze"],
        ["ASPM", "Axonius Security for AI",
         "Discern Security; Dawnguard; Bold Security"],
        ["Services", "Accenture Cyber.ai",
         "Deloitte Cyber AI; PwC Cyber AI"],
        ["Emerging", "DataTribe",
         "Dream"],
    ],
    "movements": {
        "newCount": 4,
        "grewFrom": 494,
        "grewTo": 498,
        "newClusters": [],
        "acquisition": ("Crimson Ray (stealth AI-agent-security startup; Google/Microsoft/Netskope founders) acquired by "
                        "Cisco for an undisclosed sum on Dec 10, 2026 and folded into Splunk — Cisco's fourth AI-security "
                        "acquisition of 2026 (after Galileo Technologies, Widefield Security, Astrix Security), all marked "
                        "for Splunk platform integration toward 'human-governed agentic operations'."),
        "tierHighlights": [
            "Method Security (Washington, DC) → leader / T1 — $140M Series B at $1.4B (Elad Gil, Thrive, General Catalyst, a16z, Blackstone); FedRAMP High; US Space Force + US Cyber Command logos; ex-Palantir/NSA/USAF founders",
            "Crimson Ray (stealth) → established / T2 — acquired by Cisco/Splunk; 4th AI-security acquisition of 2026; 'human-governed agentic operations'",
            "KonaSense (São Paulo, Brazil) → niche / T2 — $6.3M (14B, Google AI Futures Fund, Monashees); serial-exit founder + ModSecurity creator as CTO; first LatAm AI-governance entrant",
            "Isomorph (SF / Bengaluru) → niche / T2 — $3.5M RTP Global; 10 customers (Shadowfax, Practo); 21 US patents; shadow-AI appsec",
        ],
        "t3Flags": [],
        "context": ("4 net-new entries (494 → 498), all from the 2026-12-13 daily scan; no cluster created or retired. "
                    "Defining developments: (1) Method Security's $140M Series B at $1.4B makes autonomous offensive AI a "
                    "government-validated, vendor-backed category; (2) Cisco/Splunk's Crimson Ray acquisition — the fourth "
                    "of 2026 — signals the SIEM incumbents are buying their agent-control-plane layer; (3) KonaSense brings "
                    "Google-backed AI governance to Latin America; (4) Isomorph secures the emerging shadow-AI appsec "
                    "surface. No T3/PR-only entries this cycle — all four finds carry independent funding or acquisition "
                    "corroboration."),
    },
    "geo": ("This cycle broadens the map further. Washington, DC (Method Security) leads as the week's top signal; "
            "Crimson Ray is stealth (likely SF Bay Area) on acquisition by Cisco; São Paulo, Brazil (KonaSense) is the "
            "first Latin American entrant and the clearest sign that AI-governance funding is globalizing; San Francisco/"
            "Bengaluru (Isomorph) adds a dual-coast US/India shadow-AI appsec play. Compared to last cycle's SF/Tel Aviv "
            "recentering, this week adds the US federal axis (DC) and the first South American presence."),
}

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
