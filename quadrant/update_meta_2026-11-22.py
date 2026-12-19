#!/usr/bin/env python3
import json

P = 'reports/2026-11-22-quadrant-data.json'
d = json.load(open(P))
m = d['meta']

m['date'] = '2026-11-22'
m['orgCount'] = 452
m['clusterCount'] = 14
m['newCount'] = 13
m['prevDate'] = '2026-11-15'

m['execSummary'] = [
 {"headline":"Palo Alto Networks pays $4.5B cash for Applied Compute — secure AI infrastructure is now a board-level line item.",
  "body":"PANW acquired Applied Compute (founded May 2025 by ex-OpenAI researchers; ~$100M ARR; Elad Gil/A.Capital/Lightspeed; DoorDash/Devin/Microsoft/NVIDIA customers) to train and deploy open-weight models with security built in — and to build AI that supervises other AI systems for security. This is the largest AI-native security-infrastructure exit to date and signals that 'secure AI training/inference' is a first-class CISO/CIO budget category, not a niche.",
  "action":"Brief PANW on how the Applied Compute stack folds into Prisma/Strata, and start scoping sovereign/private model training for regulated workloads.",
  "tag":"Secure AI infra · High"},
 {"headline":"Autonomous offensive AI breaks into the mainstream — a real-world RCE zero-day, plus two funded continuous-pentest platforms.",
  "body":"Theori's Xint (DARPA-funded AIxCC) found nginx2root, a critical NGINX RCE zero-day, and counts Samsung/Microsoft/Google/Okta/Meta as customers; Terra Security ($38M, Felicis/Dell, Fortune-500 logos) and Escape ($18M Series A, Balderton) both shipped continuous autonomous pentest that runs on every release; Calif (Thai Duong + lcamtuf) found a critical Java bug using GPT-6 Cyber. Autonomous attackers-vs-defenders AI is graduating from research to production red teaming.",
  "action":"Put autonomous continuous pentest on the appsec roadmap — pilot Xint or Terra against a production scope and compare findings to your manual pentest baseline.",
  "tag":"Offensive AI · High"},
 {"headline":"'AI Security Engineering' crystallizes as a named category — Verosecurity and Metano fund the agent control-plane.",
  "body":"Verosecurity ($11M, TLV Partners) launched an AI Runtime Governor that converts security goals into enforced controls mapped to OWASP Agentic Top 10 / MITRE ATT&CK / EU AI Act, and seeded AISecurityEngineering.org; Metano ($12M, Sierra Ventures) shipped a Hive graph that links agent tasks/identities/tools/actions for pre-breach behavioral detection; Endeem ($2.5M pre-seed) targeted agent identity for the 'agents borrow human credentials' gap.",
  "action":"Stand up an agent control-plane shortlist now — this cluster is funding-dense and will consolidate into platform vendors within 12-18 months.",
  "tag":"Agent control-plane · High"},
 {"headline":"Agentic SecOps gets a platform relaunch — BlinkOps ships BlinkOS after $100M+ raised.",
  "body":"BlinkOps (Tel Aviv/Austin, founders ex-Secdo→PANW) launched BlinkOS, a 'secure operating system for agentic security operations' with a control plane for an agentic security workforce, 30k+ integrations and Fortune Cyber 60 recognition — an attempt to be the unifying governance layer on top of fragmented point agents.",
  "action":"Watch whether BlinkOS wins the 'OS for the SOC's agents' position, or if incumbent SOAR (Tines, Torq, Dropzone) absorbs the same capability.",
  "tag":"Agentic SOC · Med"},
 {"headline":"AI-native DFIR, C-SCRM and sovereign MDR diversify the mid-market.",
  "body":"Extrordinas (ex-CrowdStrike IR + ex-FBI, $1.5M) extended AI-native IR; Fortress Command (Orlando) launched an AI-native C-SCRM platform serving 8 of the top-10 US utilities; Sovera (Copenhagen) shipped a sovereign AI-native MDR running GPUs in its own EU data center. The tail of the market is filling in around compliance-heavy verticals.",
  "action":"For critical-infrastructure or EU-regulated programs, add Fortress Command (C-SCRM) and Sovera (sovereign MDR) to the watch list.",
  "tag":"Vertical AI security · Med"},
]

m['topRecommendations'] = [
 {"name":"Xint (Theori)","role":"Autonomous AI red teaming / offensive AI","action":"Connect with","domain":"Offensive security / red team","priority":"High",
  "body":"DARPA AIxCC-funded; found nginx2root (critical NGINX RCE) in Nov 2026; Samsung (formal), Microsoft, Google, Okta, Meta customers; 40+ DEF CON-tier engineers. The rare autonomous-offensive-AI vendor with real CVEs and Fortune-500 logos instead of marketing claims (T1).",
  "question":"How does Xint scope and contain an autonomous probe so a CISO can run it against production without tipping over a live service — and can you share the nginx2root finding's timeline from discovery to responsible disclosure?"},
 {"name":"Palo Alto Networks (Applied Compute)","role":"Secure AI training / inference infrastructure","action":"Adopt / pilot","domain":"AI infrastructure + platform security","priority":"High",
  "body":"$4.5B cash acquisition of Applied Compute (~$100M ARR; DoorDash/Devin/Microsoft/NVIDIA). PANW will use it to build AI that supervises other AI for security. The clearest signal that secure model training/inference is now a strategic budget category.",
  "question":"Where does Applied Compute sit in Prisma/Strata versus your existing secure-AI and DSPM roadmaps, and what does sovereign or on-prem training look like for regulated data?"},
 {"name":"Verosecurity","role":"AI Security Engineering / agent runtime governance","action":"Connect with / pilot","domain":"AI governance + appsec + platform","priority":"Med-High",
  "body":"$11M seed (TLV Partners); coining 'AI Security Engineering' with an AI Runtime Governor mapping controls to OWASP Agentic Top 10 / MITRE ATT&CK / EU AI Act / ISO 42001; AISecurityEngineering.org educational play; hybrid + on-prem (T2).",
  "question":"How do you keep runtime policy enforcement aligned with current code and agent behavior as teams ship weekly, without becoming a manual gate?"},
]

m['clusterLeaders'] = [
 ["Control-plane","Akto","Primary; Lyzr OpenController; Tenet; Ultra; AIBound; Fiddler AI; Sysdig AI Defense; Armorer Labs; Northstar Security; Bay; WhiteMatter; AIR Security; Cisco Project Quarry; BeyondTrust AI Agent Security; Verosecurity ▲; Metano ▲"],
 ["SOC","TENEX.AI","Mave; Mate Security; Dropzone; Securonix ABA; Artemis Security; Frontier Security; Daylight Security; Asymmetric Security; Cydelphi; Loom Security ▲; BlinkOps (BlinkOS) ▲; CyberKord ▲; Extrordinas ▲; Sovera ▲"],
 ["IAM","Offroad","Oasis Security; Okta Auth0 AI; Reco; IDENTOS PolicyArc; Clutch Security; Infisical; Beltic; Endeem ▲"],
 ["Endpoint","Pluto Security","Deep Instinct; Bloom Security; Sophos AI Defense; Traceforce"],
 ["Offensive","Armadin","Novee Security; CyberAGI (SAFE); Gray Swan AI; Dreadnode; 0.security; Finite State; Lazarus AI; Terra Security ▲; Xint (Theori) ▲; Calif ▲"],
 ["AppSec/MCP","Protect AI","Seal Security; Dam Secure; JFrog AI-SEC; ThreatModeler NexusAI; Arcjet"],
 ["Email/Social","Avanan AI","DataDome AI; SlashNext AI; Apate for scam intel"],
 ["GRC","Optro","Zania; OneTrust AI; Vanta AI; Clearly AI; AIUC; Harbor; Fortress Command ▲"],
 ["DLP","Varonis Atlas","Harmonic Security; Nightfall AI; Hilt; Sentra"],
 ["Visibility","Recorded Future AI","Mandiant AI; Bitsight AI; Osavul; Astelia"],
 ["Cloud","Wiz AI Security","Palo Alto Prisma Cloud AI; Upwind; Sweet Security; Copperhelm; Applied Compute (PANW) ▲"],
 ["ASPM","Axonius Security for AI","Discern Security; Dawnguard"],
 ["Services","Accenture Cyber.ai","Deloitte Cyber AI; PwC Cyber AI"],
 ["Emerging","DataTribe","Dream"],
]

m['movements'] = {
 "newCount": 13,
 "grewFrom": 439,
 "grewTo": 452,
 "newClusters": [],
 "acquisition":"Palo Alto Networks acquired Applied Compute for $4.5B in cash (Nov 18, 2026) — the largest AI-native security-infrastructure exit to date. No other acquisitions this cycle. 13 net-new orgs from the 2026-11-18 .. 2026-11-21 daily scans; the ACH-0470 'Escape' scan row was a re-discovery of the already-tracked Escape (Paris) and was folded into its existing entry as a Continuous AI Pentesting launch update rather than a new org.",
 "tierHighlights":[
  "Applied Compute (San Francisco) → leader / T1 — acquired by PANW $4.5B; ~$100M ARR; Elad Gil/A.Capital/Lightspeed; DoorDash/Devin/Microsoft/NVIDIA",
  "Xint by Theori (Austin) → leader / T1 — DARPA AIxCC; nginx2root NGINX RCE zero-day; Samsung/Microsoft/Google/Okta/Meta; 9x DEF CON champion team",
  "Calif (Sunnyvale) → visionary / T1 — critical Java vuln via GPT-6 Cyber; Google/Anthropic/OpenAI/CoreWeave customers; Thai Duong + lcamtuf",
  "Terra Security (NYC/Tel Aviv) → leader / T2 — $38M (Felicis/Dell/SVCI); SOC 2/CREST; Fortune-500 logos; CrowdStrike/AWS Accelerator winner",
  "BlinkOps / BlinkOS (Tel Aviv/Austin) → established / T2 — $100M+ raised; Fortune Cyber 60 2025/26; 30k+ integrations",
  "Verosecurity (Tel Aviv/NY) → visionary / T2 — $11M seed (TLV Partners); AI Runtime Governor; AISecurityEngineering.org",
  "Metano (San Jose) → visionary / T2 — $12M seed (Sierra Ventures); Hive graph runtime detection",
  "Fortress Command (Orlando) → established / T2 — AI-native C-SCRM; 8 of top-10 US investor-owned utilities",
  "Loom Security (Lawrence KS) → niche / T2 — CINQUE observability; CRN 2026 Stellar Startup",
  "CyberKord (Milan) → niche / T2 — AI-native SOAR digital twin; €2.7M (360 Capital)",
  "Endeem (Seattle) → niche / T2 — $2.5M pre-seed (Beta Boom/Auriga); agent identity",
  "Extrordinas (El Segundo) → niche / T2 — ex-CrowdStrike IR + ex-FBI; $1.5M pre-seed",
  "Escape (re-scan, not new) — Continuous AI Pentesting launch (Nov 19); $22M total (Balderton/IRIS)"
 ],
 "t3Flags":[
  "Sovera Security (Copenhagen) — T3: €535K (Danish EIFO) pre-seed, no named customer logos; 'sovereign AI-native MDR' is currently positioning rather than verified traction — watch, don't brief yet."
 ],
 "context":"13 net-new orgs (439 → 452); Escape re-scanned for its Continuous AI Pentesting launch and folded into its existing entry. No cluster created or retired. Defining developments: (1) PANW's $4.5B Applied Compute acquisition makes secure AI training/inference a board-level category; (2) autonomous offensive AI reaches mainstream credibility — Xint's nginx2root zero-day plus Terra ($38M), Escape ($18M) and Calif (GPT-6 Cyber) — the strongest offensive-AI week yet; (3) 'AI Security Engineering' / agent control-plane keeps its funding cadence (Verosecurity $11M, Metano $12M, Endeem $2.5M); (4) BlinkOps relaunches as BlinkOS, an 'OS for agentic security operations'; (5) vertical fill-in (C-SCRM, sovereign MDR, DFIR) diversifies the mid-market."
}

m['geo'] = "This cycle's 13 net-new orgs span the US, Israel, Denmark and Italy, with a strong Tel Aviv / US-dual-HQ pattern. Palo Alto dominates the M&A signal via Applied Compute (San Francisco), while offensive AI is geographically concentrated: Xint (Austin), Terra Security (New York/Tel Aviv), Calif (Sunnyvale) and Escape (Paris). Agent control-plane funding splits Tel Aviv/New York (Verosecurity), San Jose (Metano) and Seattle (Endeem). BlinkOps anchors Tel Aviv/Austin for agentic SecOps. European sovereign angles emerge from Copenhagen (Sovera) and Milan (CyberKord); critical-infrastructure C-SCRM from Orlando (Fortress Command). Compared to last cycle's Tel Aviv-heavy top tier, this week the top signal is San-Francisco-led (the $4.5B Applied Compute exit) with offensive AI clustered across Texas and the Bay Area."

json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
print('meta updated; orgCount =', d['meta']['orgCount'], 'newCount =', d['meta']['newCount'])
