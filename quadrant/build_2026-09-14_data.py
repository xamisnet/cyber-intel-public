#!/usr/bin/env python3
"""Build reports/2026-09-14-quadrant-data.json from 2026-09-13 base + 17 new SG orgs (Singapore targeted scan)."""
import json, copy

BASE = '/home/csimax/ai-cyber-horizon/reports/2026-09-13-quadrant-data.json'
OUT = '/home/csimax/ai-cyber-horizon/reports/2026-09-14-quadrant-data.json'

d = json.load(open(BASE))
clusters = {c['id']: c for c in d['clusters']}

def org(name, hq, tier, signal, size, note, x, y, cid, is_new=True):
    return {"name": name, "hq": hq, "tier": tier, "signal": signal, "size": size,
            "note": note, "x": x, "y": y, "cluster": cid,
            "clusterName": clusters[cid]['name'], "isNew": is_new}

# ---------------- new orgs per cluster ----------------
adds = {
 'B': [
   org("Ensign InfoSecurity","Singapore","established",
       "T1 (Agentic SOC GovWare 2025 product docs + Business Times on Temasek ownership consolidation)","Enterprise",
       "Agentic SOC with autonomous AI defenders carrying memory/context across tasks — machine-speed detection with human oversight; Asia's largest pure-play MSSP (managed SOC/threat intel/IR + AI red-teaming via Infinities Lab). Temasek-controlled (Ensign Technologies majority; StarHub exited ~16.8% stake in S$115-121M deal, 2024). The APAC-enterprise entrant into agentic SecOps.",70,62,'B'),
   org("ST Engineering Cyber","Singapore","established",
       "T1 (agentic AI SOC solution page + Business Times newsroom; SGX-listed)","Enterprise",
       "Agentic AI SOC on an agent-first architecture: multi-agent orchestration + CyberGPT-branded agentic chat assistant grounded on curated knowledge for incident investigation; Cybersecurity Centre of Excellence (Oct 2025) with OneSecure brand; defence/transport/smart-city. Temasek ~50.7% shareholder.",66,58,'B'),
   org("NCS Group (Singtel)","Singapore","established",
       "T2 (GovWare 2025 official comms; no independent deep-dive press)","Enterprise",
       "cloudDFN agentic AI security operations platform: agentic AI, AI-powered SecOps & SOC, unified risk & exposure management; Singtel's enterprise tech/cyber services arm.",58,48,'B'),
 ],
 'D': [
   org("Flexxon (X-PHY)","Singapore","niche",
       "T2 (WIPO Global Award 2023 + Lenovo partnership + Straits Times)","Mid",
       "X-PHY AI-embedded SSD runs on-device ML detecting ransomware/anomalous behaviour at the hardware layer ('world's first embedded-AI cyber solution'); AI-protected laptops with Lenovo; X-PHY Inc. spun out in 2024/25 restructuring.",42,58,'D'),
   org("V-Key","Singapore","niche",
       "T2 (DealStreetAsia funding + primary product docs; ARR unverified)","Mid",
       "V-OS mobile app shielding + PANDA AI Android malware detection (permission/anomaly analysis); V-Key.AI adds AI liveness and deepfake-spoof-resistant identity verification. ~US$16M raised; Series B with Alibaba/Alipay (2018).",48,42,'D'),
 ],
 'E': [
   org("ArmourZero","Singapore","niche",
       "T2 (fintech.global + Gobi Partners investment Feb 2025)","Startup",
       "AI automated vulnerability management platform: proactive discovery + remediation, AI identifies false positives and prioritises fixes for modern application security.",40,50,'E'),
 ],
 'F': [
   org("Vulcan (AIFT Group)","Singapore","niche",
       "T2 (product site + CyberSG TIG CyberBoost listing + Global AI Assurance Pilot; parent group AIFT is HK-based)","Startup",
       "Patented GenAI security platform: Vulcan Attack proactive red-teaming + Vulcan Protect policy-enforced runtime guardrails; bank/FI/AI-company customers across Asia & Middle East; CyberBoost Catalyse 2025 + early-interest AI Tester Accreditation firm.",42,66,'F'),
   org("cloudsineAI","Singapore","niche",
       "T2 (NUS Enterprise press + CyberBoost Catalyse 2025 cohort)","Startup",
       "GenAI Firewall secures GenAI applications by detecting suspicious prompts and blocking sensitive data leaks (WebOrion lineage); inaugural CyberBoost Catalyse cohort (2025).",34,58,'F'),
 ],
 'G': [
   org("HawkShield","Singapore","niche",
       "T3 (marketing-only; Tracxn unfunded; no independent press — treat cautiously)","Startup",
       "AI-powered email data security: AI-driven email encryption, DLP, insider-threat and phishing detection for Gmail/Outlook; ops in SG/MY/IN/NL. Only SG-HQ'd entrant found in the AI-email lane; thin external validation.",20,45,'G'),
 ],
 'H': [
   org("Resaro","Singapore","niche",
       "T2 (IMDA directory + AVF Global AI Assurance Pilot + independent press)","Startup",
       "Independent third-party AI assurance provider: AI testing tools evaluating performance/safety/security of dual-use & LLM systems for defence/gov/critical operators; co-HQ Singapore + Germany; early-interest firm for Singapore AI Tester Accreditation (2026).",42,64,'H'),
   org("AIDX TECH","Singapore","niche",
       "T2 (Zelos case study + PitchBook + Synapxe MOU)","Startup",
       "Automated AI safety testing & certification SaaS across LLMs, AI agents, GenAI apps, voice & vision (RobustDX/HalluDX); aligned with AI Verify + EU AI Act; strategic innovation partner of Synapxe (SG HealthTech); Zelos + PIXEL backed.",40,60,'H'),
   org("Knovel Engineering","Singapore","niche",
       "T2 (gov-published sandbox brief + press; org details self-described)","Startup",
       "Engineering consultancy for bespoke risk-based testing of AI systems incl. agentic AI; IMDA Global AI Assurance Sandbox participant; early-interest AI Tester Accreditation firm.",30,52,'H'),
 ],
 'J': [
   org("Group-IB","Singapore","established",
       "T1 (official SG global-HQ press releases + SG SOC monitoring licence + product docs)","Enterprise",
       "Unified Risk Platform: threat intelligence, digital risk protection, fraud prevention, managed SOC; AI Assistant (2024) embeds GenAI into intel workflows, ML powers fraud/disinformation detection; 400+ staff, 60+ countries. Global HQ Singapore since 2018/19; divested Russian ops 2023.",76,60,'J'),
   org("StealthMole","Singapore","niche",
       "T2 (TechCrunch + SecurityWeek + $7M Series A Mar 2024, Korea Investment Partners)","Startup",
       "AI-powered dark-web/OSINT threat intelligence (Asia-focused): ransomware groups, credential leaks, underground markets with AI-assisted analysis + early-warning alerts; founded 2022.",52,68,'J'),
   org("Protos Labs","Singapore","niche",
       "T2 (Business Wire + Security Boulevard + e27; RSAC 2026 freemium launch)","Mid",
       "Agentic platform Protos AI deploys AI agents that reason like human analysts for cyber threat intelligence (freemium at RSAC 2026); earlier core = cyber risk quantification; ex-Booz Allen founders; closest SG play to agent-security control plane ('Agent to Agent Security' RSA 2026 Summit).",46,62,'J'),
 ],
 'K': [
   org("Horangi Cyber Security (Bitdefender)","Singapore","established",
       "T2 (Bitdefender acquisition press + MSSP Alert + Dealroom; acquired Jun-Aug 2023)","Mid",
       "Warden: agentless CSPM/CIEM posture, misconfiguration + entitlement risk scoring across AWS/Azure/GCP with AI/ML risk analytics; operates from Singapore as Bitdefender's cloud security unit (GravityZone Unified Risk & Security Analytics). ACQUIRED by Bitdefender 2023 — NOT CrowdStrike.",58,52,'K'),
 ],
 'L': [
   org("Blackpanda","Singapore","niche",
       "T3 on AI-native framing (IR/DFIR services traction itself T1; AI emerging)","Mid",
       "Cyber emergency response/DFIR + cyber insurance broking across Asia (IR-1 subscription); AI use emerging/self-described rather than core AI-native product — flagged weak AI-native; ~US$21.7M aggregate Series A (latest US$6.7M Sep 2024; Singtel Innov8, Gaw, WI Harper).",52,32,'L'),
 ],
}

for cid, orgs in adds.items():
    c = clusters[cid]
    for o in orgs:
        c['orgs'].append(o)
    c['count'] = len(c['orgs'])

# ---------------- cluster summary/recommendation touches ----------------
clusters['B']['summary'] += " New this cycle (SG targeted scan): Ensign InfoSecurity's Agentic SOC, ST Engineering's agentic AI SOC and NCS cloudDFN make Singapore the first APAC node with three enterprise agentic-SOC offers."
clusters['B']['recommendation'] += " SG option: Ensign or ST Engineering for APAC-region SOC modernisation pilots."
clusters['D']['summary'] += " New this cycle (SG): Flexxon's X-PHY AI-embedded SSD (hardware-layer ransomware ML) and V-Key's mobile shielding + PANDA AI malware detection broaden the lane beyond US prevention-first startups."
clusters['E']['summary'] += " New this cycle (SG): ArmourZero (Gobi-backed AI vulnerability management) joins the enterprise-pentest flank."
clusters['F']['summary'] += " New this cycle (SG): Vulcan (AIFT) red-team/guardrail platform and cloudsineAI's GenAI Firewall add an Asia-native runtime-guardrail pair; both emerged from the SG CyberBoost Catalyse funnel."
clusters['G']['summary'] += " New this cycle (SG): HawkShield (T3, marketing-only AI email encryption/DLP/phishing) — the only SG entrant; treat cautiously."
clusters['H']['summary'] += " New this cycle (SG): the IMDA/AVF assurance ecosystem (AI Tester Accreditation, Global AI Assurance Sandbox) is minting a native tester lane — Resaro, AIDX TECH and Knovel Engineering join AI Verify Foundation and Cyber Sierra."
clusters['J']['summary'] += " New this cycle (SG): Group-IB (T1, global intel HQ), StealthMole (AI dark-web) and Protos Labs (agentic CTI) make Singapore a real threat-intel node."
clusters['K']['summary'] += " New this cycle (SG): Horangi/Bitdefender Warden (acquired 2023, operating from Singapore) adds the region's CSPM/CIEM anchor."
clusters['L']['summary'] += " New this cycle (SG): Blackpanda (IR/DFIR + cyber insurance, weak AI-native — flagged T3)."

# ---------------- meta ----------------
m = d['meta']
m['date'] = '2026-09-14'
m['prevDate'] = '2026-09-13'
m['orgCount'] = 208
m['newCount'] = 17
m['execSummary'] = [
 {"headline":"Singapore is now a first-class node in the AI-cyber map — 17 SG-HQ'd orgs verified across 9 of 14 clusters.",
  "body":"A targeted scan (2026-09-14) across every quadrant category found 17 genuinely Singapore-headquartered, AI-native cyber organisations to add — from enterprise agentic-SOC incumbents (Ensign, ST Engineering, NCS) to a funded startup lane (StealthMole, Protos Labs, Vulcan, ArmourZero, cloudsineAI) and an assurance-testing cluster (Resaro, AIDX, Knovel) that barely exists anywhere else. Five lanes returned no SG-HQ'd vendor: agent control-plane (A), agent identity/NHI (C), AI DLP (I), agentic IDR (M) and TPRM (N).",
  "action":"Re-baseline your APAC vendor map: Singapore is no longer a services-only market — it now fields credible product plays in SOC, intel, appsec and assurance.",
  "tag":"Map update"},
 {"headline":"The enterprise agentic-SOC trio is the anchor: Ensign InfoSecurity, ST Engineering and NCS all shipped agentic SOC offers.",
  "body":"Ensign unveiled an Agentic SOC at GovWare 2025 (autonomous AI 'defenders' with memory/context, human oversight; Temasek-controlled), ST Engineering runs an agent-first AI SOC (CyberGPT assistant) plus a Cybersecurity CoE (Oct 2025, OneSecure), and NCS markets cloudDFN agentic AI SecOps. For APAC-region estates this is the first credible local alternative to the US hyperscaler/startup stack.",
  "action":"For APAC SOC modernisation, shortlist Ensign and ST Engineering alongside TENEX.AI/Exaforce; ask how their agents govern autonomous response and what telemetry they ingest.",
  "tag":"Agentic SOC"},
 {"headline":"Singapore's AI-assurance ecosystem is minting a vendor lane the rest of the world doesn't have.",
  "body":"IMDA/CSA infrastructure — AI Verify Foundation, the Global AI Assurance Sandbox and the new AI Tester Accreditation Programme (2026) — has produced a native cohort of testers: Resaro (co-HQ SG+DE, defence/gov focus), AIDX TECH (Synapxe partner, EU AI Act alignment) and Knovel Engineering, plus Vulcan's assurance-arm. Cyber Sierra (already catalogued) is the agentic-GRC complement.",
  "action":"Track the AI Tester Accreditation roster — accredited SG testers are a low-cost, standards-aligned assurance option for AI-in-regulated-industry rollouts.",
  "tag":"Assurance"},
 {"headline":"Threat-intel depth: Group-IB (T1) is HQ'd in Singapore, and StealthMole + Protos Labs add AI-native intel.",
  "body":"Group-IB's global HQ has been Singapore since 2018/19 (400+ staff, 60+ countries; AI Assistant embedding GenAI into intel workflows since 2024). StealthMole ($7M Series A, Korea Investment Partners) does AI dark-web/OSINT early-warning. Protos Labs (ex-Booz Allen founders) launched a freemium agentic CTI platform at RSAC 2026 — AI agents that reason like analysts, and the closest SG play to agent-security.",
  "action":"For APAC threat intel, evaluate Group-IB's Unified Risk Platform against the US/IL leaders; pilot Protos AI's freemium tier for agentic intel workflow.",
  "tag":"Threat intel"},
 {"headline":"M&A reality-check: Horangi went to Bitdefender, not CrowdStrike — and Trustwave is no longer Singapore's.",
  "body":"Verified this cycle: Horangi Cyber Security was acquired by Bitdefender (announced Jun 28 2023, completed Aug 2023) and now runs as the Singapore-based cloud-security unit behind GravityZone — the common 'CrowdStrike acquired Horangi' attribution is wrong. Trustwave (Singtel) was sold to LevelBlue/AT&T in July 2025 and is now US-HQ'd, so it was excluded from the SG list. Dathena (the one SG AI-DLP hope) went to Proofpoint in Jan 2022 — hence the DLP gap.",
  "action":"Correct vendor maps: cite Horangi as Bitdefender, drop Trustwave from Singapore sourcing, and treat SG AI DLP as an open buying lane.",
  "tag":"M&A"},
 {"headline":"Five categories have no Singapore-HQ'd AI-native vendor — procurement gaps, not oversights.",
  "body":"Clusters A (agent control-plane), C (agent identity/NHI), I (AI DLP), M (agentic IDR) and N (TPRM) returned no SG-HQ'd orgs after dedicated sweeps (Tech in Asia, DealStreetAsia, e27, CyberSG TIG, IMDA/CSA directories). The closest adjacent plays: Protos Labs on agent security (J), Cyber Sierra on GRC/TPRM-adjacent (H).",
  "action":"For those five lanes, keep sourcing US/Israel/EU; revisit Singapore in a quarter — CyberBoost Catalyse and the TIG grants are actively funding new SG AI-cyber companies.",
  "tag":"Gap map"},
]
m['topRecommendations'] = [
 {"name":"Group-IB","role":"Global threat intelligence / digital risk protection","action":"Connect with","domain":"Threat intel, Singapore","priority":"High","body":"T1: global HQ in Singapore, 400+ staff across 60+ countries; Unified Risk Platform with a GenAI AI Assistant; SG SOC monitoring licence; divested Russia 2023. The enterprise-grade SG intel anchor for APAC estates.","question":"How does the AI Assistant change analyst workflows for digital-risk and fraud hunting, and what does a Singapore-region deployment look like?"},
 {"name":"Ensign InfoSecurity","role":"Agentic SOC / managed security (MSSP)","action":"Connect with","domain":"SOC, Singapore","priority":"High","body":"T1: Asia's largest pure-play MSSP, Agentic SOC (GovWare 2025) with autonomous defenders and human oversight; Temasek-controlled with full-stack IR/threat-intel + Infinities Lab AI red-teaming.","question":"Where do your autonomous defenders stop and human analysts take over, and how does the Agentic SOC price against hyperscaler agentic stacks?"},
 {"name":"Protos Labs","role":"Agentic cyber threat intelligence (Protos AI)","action":"Explore / pilot","domain":"Threat intel, Singapore","priority":"Med","body":"T2: ex-Booz Allen founders; freemium agentic CTI platform launched RSAC 2026; AI agents that reason like human analysts; cyber-risk-quantification roots; 'Agent to Agent Security' RSA 2026 Summit talk — closest SG play to agent-security.","question":"What is the engagement model for the freemium tier, and how do your agents' findings verify against analyst-reviewed intel?"},
]
m['movements'] = {
 "newCount": 17,
 "grewFrom": 191,
 "grewTo": 208,
 "newClusters": [],
 "acquisition": "SG M&A reality-check (verified 2026-09-14): Horangi Cyber Security → Bitdefender (announced Jun 28 2023, completed Aug 2023; Warden cloud-security unit still operating from Singapore — NOT CrowdStrike); Dathena → Proofpoint (Jan 2022; explains the SG AI-DLP gap); Trustwave → LevelBlue/AT&T (US HQ, Jul 2025 — excluded from the SG list).",
 "tierHighlights": [
   "Group-IB → T1 (official SG global-HQ press releases + SG SOC monitoring licence + 60-country footprint).",
   "Ensign InfoSecurity → T1 (Agentic SOC GovWare 2025 product docs + Business Times Temasek-ownership coverage).",
   "ST Engineering Cyber → T1 (agentic AI SOC solution page + Business Times; SGX-listed, Temasek ~50.7%).",
 ],
 "t3Flags": [
   "HawkShield (marketing-only AI email security; Tracxn unfunded; no independent press)",
   "Blackpanda (IR/DFIR services traction is real, but AI-native claim is emerging/self-described — flagged)",
 ],
 "context": "Targeted Singapore scan (2026-09-14): 17 SG-HQ'd AI-native orgs verified across 9 of 14 clusters; NO FINDS in A (agent control-plane), C (agent identity/NHI), I (AI DLP), M (agentic IDR), N (TPRM).",
}
m['geo'] = "Singapore is now the strongest APAC node: 21 SG-HQ'd orgs tracked (17 new this cycle + Cyber Sierra, Scantist, AI Verify Foundation, IMDA-CSA-GovTech + Google AI Agents Sandbox) across 9 clusters, powered by the IMDA/CSA assurance ecosystem (AI Verify, AI Tester Accreditation, Global AI Assurance Sandbox, CyberBoost Catalyse/TIG grants). Tel Aviv remains the densest single node overall (~20+ orgs), with New York and San Francisco/Bay Area the dominant US hubs. No other new geography this cycle (SG-focused run)."

json.dump(d, open(OUT, 'w'), indent=1, ensure_ascii=False)
print("wrote", OUT, "| orgCount:", m['orgCount'], "| newCount:", m['newCount'])
for cid in sorted(adds):
    print(f"  {cid}: {clusters[cid]['count']}")
