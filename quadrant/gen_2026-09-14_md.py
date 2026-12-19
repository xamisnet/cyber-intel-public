#!/usr/bin/env python3
"""Generate reports/2026-09-14-quadrant.md — Singapore targeted scan edition."""
import re

OLD = '/home/csimax/ai-cyber-horizon/reports/2026-09-13-quadrant.md'
OUT = '/home/csimax/ai-cyber-horizon/reports/2026-09-14-quadrant.md'

old = open(OLD, encoding='utf-8').read()

# ---- extract carried-forward appendix rows (union of old two tables, strip ▲) ----
new_tbl = re.search(r'### ▲ = new this cycle \(50\)\n(.*?)\n\n### All tracked', old, re.S).group(1)
carry_tbl = re.search(r'### All tracked orgs \(141 carried forward\)\n(.*?)\n\n## Appendix B', old, re.S).group(1)
rows = []
for line in (new_tbl + '\n' + carry_tbl).splitlines():
    if line.startswith('|') and not line.startswith('|---') and 'Org |' not in line:
        rows.append(line.replace('| ▲ ', '| '))
assert len(rows) == 191, len(rows)
carried = '\n'.join(rows)

sg_new = """| Org | HQ city, country | Cluster |
|---|---|---|
| ▲ Ensign InfoSecurity | Singapore, Singapore | AI-Native SOC |
| ▲ ST Engineering Cyber | Singapore, Singapore | AI-Native SOC |
| ▲ NCS Group (Singtel) | Singapore, Singapore | AI-Native SOC |
| ▲ Flexxon (X-PHY) | Singapore, Singapore | AI-Native Endpoint Security |
| ▲ V-Key | Singapore, Singapore | AI-Native Endpoint Security |
| ▲ ArmourZero | Singapore, Singapore | AI Offensive |
| ▲ Vulcan (AIFT Group) | Singapore, Singapore | LLM/GenAI AppSec |
| ▲ cloudsineAI | Singapore, Singapore | LLM/GenAI AppSec |
| ▲ HawkShield | Singapore, Singapore | AI Email |
| ▲ Resaro | Singapore, Singapore (co-HQ Berlin, DE) | AI GRC |
| ▲ AIDX TECH | Singapore, Singapore | AI GRC |
| ▲ Knovel Engineering | Singapore, Singapore | AI GRC |
| ▲ Group-IB | Singapore, Singapore | AI Visibility, Intel & Runtime Enablers |
| ▲ StealthMole | Singapore, Singapore | AI Visibility, Intel & Runtime Enablers |
| ▲ Protos Labs | Singapore, Singapore | AI Visibility, Intel & Runtime Enablers |
| ▲ Horangi Cyber Security (Bitdefender) | Singapore, Singapore | Cloud & Infrastructure Security AI |
| ▲ Blackpanda | Singapore, Singapore | Enterprise AI-Security Services |"""

cluster_b = """### B — AI-Native SOC / Agentic SecOps & SIEM (36 orgs, +3 new)
**Comparison:** The hyperscaler anchors (Google Cloud agentic defense, Microsoft Project Perception) now have a funded pure-play flank: TENEX.AI ($250M B; #1 IT-Harvest; ~$25M contracted revenue), Exaforce ($125M B; Exabots + knowledge graph), eSentire Atlas (THN Best Agentic AI Security Platform 2026), CrowdStrike Falcon IQ (NVIDIA AgentWorks), Sevii, Tidemark Intercept (T3), plus acquisitions Radiant Security→Cribl and Observo AI→SentinelOne. **SG targeted scan:** Ensign InfoSecurity's Agentic SOC (GovWare 2025 — autonomous AI 'defenders' carrying memory/context across tasks with human oversight; Asia's largest pure-play MSSP; Temasek-controlled), ST Engineering's agent-first AI SOC (CyberGPT assistant grounded on curated knowledge; Cybersecurity CoE Oct 2025; OneSecure) and NCS cloudDFN (Singtel) make Singapore the first APAC node with three enterprise agentic-SOC offers.
**Interpretation:** The cluster bifurcates into platform bundles (Falcon IQ, Project Perception) vs. specialist agentic-SOC/MDR startups (TENEX, Exaforce, Dropzone, Torq) — and now a regional enterprise trio (Ensign/ST Engineering/NCS) that gives APAC-region estates a credible local alternative to the US stack.
**Recommendation:** Connect with TENEX.AI and Exaforce for an agentic-MDR pilot (High); for APAC SOC modernisation shortlist Ensign or ST Engineering and ask how their agents govern autonomous response (High). Owning team: SOC. Priority: High."""

cluster_d = """### D — AI-Native Endpoint Security (5 orgs, +2 new)
**Comparison:** Glow, Ent.AI and Bloom remain prevention-first stealth-exit endpoint plays, none with a named enterprise logo yet. **SG targeted scan:** Flexxon's X-PHY AI-embedded SSD (on-device ML detecting ransomware at the hardware layer; WIPO Global Award 2023; Lenovo partnership) and V-Key (V-OS mobile shielding + PANDA AI Android malware detection + deepfake-resistant AI liveness) broaden the lane beyond US prevention-first startups into hardware-layer and mobile AI security.
**Interpretation:** Still the funding-densest, traction-thinnest cluster — but SG adds the two most differentiated angles: hardware-embedded ML (Flexxon) and mobile-app-shielding AI (V-Key).
**Recommendation:** Watch all five; bake off vs. CrowdStrike AI / SentinelOne on agent-exploit blocking (Med-High); brief Flexxon if storage-layer ransomware defense is a priority (Med). Owning team: Endpoint/EDR. Priority: Med."""

cluster_e = """### E — AI Offensive / Continuous Pentest & AppSec (27 orgs, +1 new)
**Comparison:** Irregular ($80M A at ~$450M) and Dreadnode (In-Q-Tel) lead the frontier-eval sub-lane; Aslan (Khosla/XYZ $20.8M) is a category of its own; DryRun Security and Prime Security push AppSec left; Horizon3/Armadin/XBOW remain the enterprise verification leaders. **SG targeted scan:** ArmourZero (Gobi Partners-backed, Feb 2025) adds an AI automated vulnerability-management platform — proactive discovery + remediation with AI false-positive identification — to the enterprise-pentest flank.
**Interpretation:** The frontier-eval lane is separating from enterprise continuous pentest; Singapore enters via the pragmatic vuln-management lane rather than frontier evals.
**Recommendation:** Contract Irregular or Dreadnode for an external eval (High); adopt DryRun Security for AI-code verification in CI (Med-High); add ArmourZero to a vuln-management bake-off for APAC (Med). Owning team: Red Team + AppSec. Priority: High."""

cluster_f = """### F — LLM/GenAI AppSec, MCP & AI Runtime Security (18 orgs, +2 new)
**Comparison:** Google Gemini 3.8 Flash Cyber joins OpenAI Daybreak and Microsoft MAI-Cyber-1-Flash as the third hyperscaler cyber model; guardrail vendors (Oligo moved to M; Lasso, White Circle) and the Prompt/Lakera incumbent bundles remain the adoption path. **SG targeted scan:** Vulcan (AIFT Group; Vulcan Attack red-teaming + Vulcan Protect runtime guardrails; CyberBoost Catalyse 2025; Global AI Assurance Pilot) and cloudsineAI's GenAI Firewall (suspicious-prompt detection + sensitive-data-leak blocking; inaugural CyberBoost cohort) add an Asia-native runtime-guardrail pair.
**Interpretation:** Cyber models are becoming a commodity layer — differentiation moves to guardrails and runtime blocking, where Singapore now fields two native options.
**Recommendation:** Keep Oligo/Lasso on the runtime-blocking shortlist (High); evaluate Vulcan for GenAI red-team + guardrail in one platform (Med); watch cloudsineAI for GenAI-firewall needs (Med). Owning team: AppSec. Priority: Med-High."""

cluster_g = """### G — AI Email / Phishing & Social Engineering (6 orgs, +1 new)
**Comparison:** Adaptive Security remains the strongest entrant (PayPal/Bose/NHL/Xerox/Figma); IronScales the established challenger; Outtake ($40M ICONIQ Series B) extends the lane to brand/vendor impersonation. **SG targeted scan:** HawkShield (AI email encryption, DLP, insider-threat and phishing detection for Gmail/Outlook) is the only SG-HQ'd entrant — flagged **T3** (marketing-only signals, Tracxn unfunded, no independent press).
**Interpretation:** Social engineering is widening from inbox phishing to AI-driven brand impersonation; Singapore's only entrant is unvalidated so far.
**Recommendation:** Pilot Adaptive Security for AI-phishing/deepfake defense (High); treat HawkShield as a watch item until independent validation appears (Low). Owning team: SOC/Email security. Priority: High."""

cluster_h = """### H — AI GRC / Human-Risk / Trust & Safety / Controls (26 orgs, +3 new)
**Comparison:** Alice remains the scale entrant (~$100M ARR); JetStream the strongest governance entrant; OWASP ACS and the CSAI Foundation give buyers a requirements vocabulary; Gambit Security ($61M) does continuous resilience validation. **SG targeted scan:** Singapore's IMDA/CSA assurance ecosystem (AI Verify Foundation, Global AI Assurance Sandbox, AI Tester Accreditation Programme 2026) is minting a native tester lane — Resaro (co-HQ SG+DE; defence/gov AI testing), AIDX TECH (automated AI safety testing & certification SaaS; Synapxe MOU; EU AI Act alignment) and Knovel Engineering (bespoke agentic-AI testing consultancy) join AI Verify Foundation and Cyber Sierra as the SG GRC/assurance cohort.
**Interpretation:** GRC now spans controls optimization, agent governance, resilience validation, standards — and, uniquely to Singapore, a formalised third-party AI-tester market that barely exists anywhere else.
**Recommendation:** Adopt OWASP ACS as your agent-procurement baseline (High); track the AI Tester Accreditation roster for low-cost standards-aligned assurance (Med); keep Cyber Sierra on the agentic-GRC shortlist (High). Owning team: GRC. Priority: High."""

cluster_j = """### J — AI Visibility, Intel & Runtime Enablers / Data Pipeline (13 orgs, +3 new)
**Comparison:** Cribl and Realm.Security anchor the data-pipeline lane; Arize (Dynatrace) anchors observability; Observo AI→SentinelOne got M&A validation; QueryStory and Arga Labs open output-integrity and agent-eval sub-lanes. **SG targeted scan:** Group-IB (T1 — global HQ in Singapore since 2018/19; Unified Risk Platform with GenAI AI Assistant; 400+ staff, 60+ countries), StealthMole (AI dark-web/OSINT early-warning; $7M Series A, Korea Investment Partners) and Protos Labs (agentic CTI platform Protos AI, freemium at RSAC 2026; ex-Booz Allen founders) make Singapore a real threat-intel node.
**Interpretation:** The lane splits into data pipeline vs. intelligence; Singapore's depth is squarely in intelligence — Group-IB is the anchor, the startups the AI-native edge.
**Recommendation:** Standardize on an AI telemetry pipeline (Cribl-style) before layering AI detection (Med); for APAC threat intel evaluate Group-IB's Unified Risk Platform (High); pilot Protos AI's freemium tier for agentic intel workflow (Med). Owning team: SecOps eng + AppSec. Priority: Med."""

cluster_k = """### K — Cloud & Infrastructure Security AI (7 orgs, +1 new)
**Comparison:** Native remains the pure-play; Sysdig Secure AI the incumbent answer; Frenos (DataTribe $3.88M) added the catalogue's first OT-security-AI entry. **SG targeted scan:** Horangi Cyber Security (acquired by Bitdefender 2023, operating from Singapore) brings Warden — agentless CSPM/CIEM posture and entitlement risk scoring across AWS/Azure/GCP with AI/ML risk analytics, now feeding GravityZone Unified Risk & Security Analytics. **M&A note:** acquired by Bitdefender (Jun-Aug 2023), NOT CrowdStrike as commonly misattributed.
**Interpretation:** Cloud-security AI extends into OT posture (Frenos) while Singapore contributes the region's CSPM/CIEM anchor inside an incumbent suite (Bitdefender).
**Recommendation:** For critical-infrastructure orgs brief Frenos on continuous OT posture validation (Med); in Bitdefender estates, evaluate Warden/GravityZone for cloud posture consolidation (Med). Owning team: Cloud security. Priority: Med."""

cluster_l = """### L — Enterprise AI-Security Services / Consulting (4 orgs, +1 new)
**Comparison:** Accenture Cyber.ai remains the services anchor; Kyndryl the counterweight; NopalCyber the AI-native MSSP alternative. **SG targeted scan:** Blackpanda (cyber emergency response/DFIR + cyber insurance broking across Asia; ~US$21.7M aggregate Series A — Singtel Innov8, Gaw, WI Harper) is the SG services entrant — flagged **T3 on AI-native framing** (IR services traction is real, but AI use is emerging/self-described rather than core).
**Interpretation:** Services spans strategy/consulting (Accenture, Kyndryl), managed AI-SOC operations (NopalCyber, eSentire Atlas) and regional IR-as-a-service (Blackpanda).
**Recommendation:** Compare NopalCyber vs. eSentire Atlas for managed agentic-SOC if in-house build isn't viable (Med); keep Blackpanda on the APAC IR retainer shortlist (Med). Owning team: CISO office. Priority: Med."""

cluster_a = """### A — Agent Control-Plane / Agent Security Platform (29 orgs, unchanged)
**Comparison:** Zenity/Onyx lead; Arcade ($60M SYN/Wipro) made action accountability a procurement line; Check Point's AI Defense Plane brings an incumbent control plane; Stacklok ToolHive and Archestra cover the MCP-gateway OSS flank; Rein Security does runtime sidecar control; Straiker's agentic kill switch (T3) is marketing-only. **SG targeted scan: NO FINDS** — every vendor in this lane is US/Israel/EU-HQ'd; the closest SG plays are Protos Labs on agent security (cluster J) and Ensign/ST Engineering on agentic SOC (cluster B).
**Interpretation:** The control plane keeps fracturing into governance, action accountability, MCP-gateway and runtime control sub-lanes.
**Recommendation:** Connect with Zenity (High); evaluate Arcade for agent-action audit (High); watch ToolHive/Archestra (Med). Owning team: AI-governance + SOC. Priority: High."""

cluster_c = """### C — AI Identity / NHI / Agent Access Governance (16 orgs, unchanged)
**Comparison:** Oasis remains the technical leader; Obsidian the unicorn with deepest logo density; Astrix the agentic-NHI reference; Cymphony (Sequoia $25M A) the agent-workforce-governance reference; CrowdStrike Agentic IdP pairs with Falcon Guardian. **SG targeted scan: NO FINDS** — no SG-HQ'd agent-identity/NHI vendor surfaced (searches incl. Tech in Asia, DealStreetAsia, e27, IMDA/CSA directories).
**Interpretation:** Identity is four buying motions: NHI security, agent-native IAM, agent-workforce governance, platform-embedded.
**Recommendation:** Pilot Cymphony for agent-workforce access governance (High); evaluate CrowdStrike Agentic IdP inside Falcon estates (High); shortlist Oasis/Astrix for NHI (Med-High). Owning team: IAM. Priority: High."""

cluster_i = """### I — AI DLP / Agent Data Security (4 orgs, unchanged)
**Comparison:** Cyberhaven Flow remains the agent-DLP reference; Above Security covers insider risk; Cloaked brings AI-privacy governance; Bonfy.AI (→Kiteworks Sep 10 2026) folds into Kiteworks' Data Control Plane. **SG targeted scan: NO FINDS** — Dathena, the one-time SG AI data-classification/DPA vendor, was acquired by Proofpoint (Jan 2022), which explains the gap; no current SG-HQ'd AI-DLP vendor exists.
**Interpretation:** AI DLP is widening from agent telemetry to inline enforcement on agent reasoning paths.
**Recommendation:** Pilot Cyberhaven Flow on LLM-gateway/agent telemetry (Med-High); evaluate Bonfy/Kiteworks for inline agent-reasoning DLP (Med). Owning team: DLP/Data. Priority: Med-High."""

cluster_m = """### M — AI Agent Runtime Security / Agentic IDR (ADR) (10 orgs, unchanged)
**Comparison:** Tenet remains the category leader-in-formation (runtime agentjacking defense); Capsule the benchmark-driven challenger (NVIDIA Nemotron, 71ms verdicts); Impart Security (Madrona $12M A) extends runtime protection to APIs/LLM workloads; Safebots (T3) patents-only. **SG targeted scan: NO FINDS** — no SG-HQ'd ADR vendor surfaced.
**Interpretation:** ADR is broadening from agent-runtime defense to API/LLM-workload runtime protection.
**Recommendation:** Pilot Tenet or Capsule for agent-runtime circuit-breaking (High); evaluate Impart for API/LLM runtime ADR (Med). Owning team: SOC + AppSec. Priority: High."""

cluster_n = """### N — AI-Native TPRM / Vendor Risk & Trust Management (7 orgs, unchanged)
**Comparison:** Lema AI leads on continuous vendor-access forensics; Zania and Vendict compete on questionnaire automation; HelmGuard (ex-Palantir co-founder) is the Verified Risk Network vision; VISO TRUST (→Protecht), HyperComply (→SecurityScorecard) and SafeBase (→Drata $250M) are the acquired incumbents. **SG targeted scan: NO FINDS** — no SG-HQ'd AI-native TPRM vendor surfaced (Cyber Sierra in H covers agentic-GRC/TPRM-adjacent for SG).
**Interpretation:** TPRM is consolidating fast (3 of 7 already acquired) while agentic pure-plays industrialize continuous vendor risk.
**Recommendation:** Adopt questionnaire automation (Zania/Vendict) (High); pilot Lema AI for continuous vendor-access forensics (High); watch HelmGuard (Med). Owning team: Third-Party Risk / GRC. Priority: High."""

exec_sum = """**1. Singapore is now a first-class node in the AI-cyber map — 17 SG-HQ'd orgs verified across 9 of 14 clusters.**
A targeted scan (2026-09-14) across every quadrant category found 17 genuinely Singapore-headquartered, AI-native cyber organisations to add — from enterprise agentic-SOC incumbents (Ensign, ST Engineering, NCS) to a funded startup lane (StealthMole, Protos Labs, Vulcan, ArmourZero, cloudsineAI) and an assurance-testing cluster (Resaro, AIDX, Knovel) that barely exists anywhere else. Five lanes returned no SG-HQ'd vendor: agent control-plane (A), agent identity/NHI (C), AI DLP (I), agentic IDR (M) and TPRM (N). **CISO action:** re-baseline your APAC vendor map — Singapore is no longer a services-only market.

**2. The enterprise agentic-SOC trio is the anchor: Ensign InfoSecurity, ST Engineering and NCS all shipped agentic SOC offers.**
Ensign unveiled an Agentic SOC at GovWare 2025 (autonomous AI 'defenders' with memory/context, human oversight; Temasek-controlled), ST Engineering runs an agent-first AI SOC (CyberGPT assistant) plus a Cybersecurity CoE (Oct 2025, OneSecure), and NCS markets cloudDFN agentic AI SecOps. For APAC-region estates this is the first credible local alternative to the US hyperscaler/startup stack. **CISO action:** shortlist Ensign and ST Engineering alongside TENEX.AI/Exaforce for APAC SOC modernisation.

**3. Singapore's AI-assurance ecosystem is minting a vendor lane the rest of the world doesn't have.**
IMDA/CSA infrastructure — AI Verify Foundation, the Global AI Assurance Sandbox and the new AI Tester Accreditation Programme (2026) — has produced a native cohort of testers: Resaro (co-HQ SG+DE, defence/gov focus), AIDX TECH (Synapxe partner, EU AI Act alignment) and Knovel Engineering, plus Vulcan's assurance arm. Cyber Sierra (already catalogued) is the agentic-GRC complement. **CISO action:** track the AI Tester Accreditation roster — accredited SG testers are a low-cost, standards-aligned assurance option.

**4. Threat-intel depth: Group-IB (T1) is HQ'd in Singapore, and StealthMole + Protos Labs add AI-native intel.**
Group-IB's global HQ has been Singapore since 2018/19 (400+ staff, 60+ countries; AI Assistant embedding GenAI into intel workflows since 2024). StealthMole ($7M Series A) does AI dark-web/OSINT early-warning. Protos Labs (ex-Booz Allen founders) launched a freemium agentic CTI platform at RSAC 2026 — and is the closest SG play to agent-security. **CISO action:** evaluate Group-IB's Unified Risk Platform for APAC threat intel; pilot Protos AI's freemium tier.

**5. M&A reality-check: Horangi went to Bitdefender, not CrowdStrike — and Trustwave is no longer Singapore's.**
Verified this cycle: Horangi Cyber Security was acquired by Bitdefender (announced Jun 28 2023, completed Aug 2023) and now runs as the Singapore-based cloud-security unit behind GravityZone — the common 'CrowdStrike acquired Horangi' attribution is wrong. Trustwave (Singtel) was sold to LevelBlue/AT&T in July 2025 and is now US-HQ'd, so it was excluded. Dathena (the one SG AI-DLP hope) went to Proofpoint in Jan 2022 — hence the DLP gap. **CISO action:** correct vendor maps accordingly.

**6. Five categories have no Singapore-HQ'd AI-native vendor — procurement gaps, not oversights.**
Clusters A (agent control-plane), C (agent identity/NHI), I (AI DLP), M (agentic IDR) and N (TPRM) returned no SG-HQ'd orgs after dedicated sweeps. The closest adjacent plays: Protos Labs on agent security (J), Cyber Sierra on GRC/TPRM-adjacent (H). **CISO action:** keep sourcing US/Israel/EU for those five lanes; revisit Singapore in a quarter — CyberBoost Catalyse and the TIG grants are actively funding new SG AI-cyber companies.

**Top briefing recommendation this week: Group-IB** (global threat intel, Singapore, High) — run it alongside **Ensign InfoSecurity** (agentic SOC for APAC, High) and **Protos Labs** (agentic CTI, Med)."""

movements = """## 3. Movements Since 2026-09-13

- **New orgs: 17 — all Singapore-HQ'd** (191 → 208), from the targeted SG scan across all 14 clusters.
- **Clusters with new SG entrants (9):** B +3 (Ensign, ST Engineering, NCS), D +2 (Flexxon, V-Key), E +1 (ArmourZero), F +2 (Vulcan, cloudsineAI), G +1 (HawkShield), H +3 (Resaro, AIDX, Knovel), J +3 (Group-IB, StealthMole, Protos Labs), K +1 (Horangi/Bitdefender), L +1 (Blackpanda).
- **No SG-HQ'd finds (5):** A agent control-plane, C agent identity/NHI, I AI DLP, M agentic IDR, N TPRM.
- **M&A reality-check (SG):**
  - Horangi Cyber Security → Bitdefender (announced Jun 28 2023, completed Aug 2023; Warden still operates from Singapore — **NOT CrowdStrike**)
  - Dathena → Proofpoint (Jan 2022; explains the SG AI-DLP gap)
  - Trustwave → LevelBlue/AT&T (US HQ, Jul 2025; excluded from the SG list)
- **Tier upgrades:** Group-IB → T1 (official SG global-HQ press releases + SG SOC monitoring licence + 60-country footprint); Ensign InfoSecurity → T1 (Agentic SOC GovWare 2025 product docs + Business Times ownership coverage); ST Engineering Cyber → T1 (agentic AI SOC solution page + Business Times; SGX-listed).
- **New T3 flags:** HawkShield (marketing-only AI email security; Tracxn unfunded); Blackpanda (IR/DFIR services traction real, AI-native claim emerging/self-described).
- **Geography:** Singapore is now the strongest APAC node — 21 SG-HQ'd orgs tracked across 9 clusters, powered by the IMDA/CSA assurance ecosystem (AI Verify, AI Tester Accreditation, Global AI Assurance Sandbox, CyberBoost Catalyse/TIG grants). Tel Aviv remains the densest single node overall (~20+ orgs); NY and SF/Bay Area remain the dominant US hubs. No other new geography this cycle (SG-focused run)."""

recs = """1. **Group-IB** — Connect with — global threat intelligence / digital risk protection, Singapore — **High** (Threat Intel). T1: global HQ in Singapore, 400+ staff across 60+ countries; Unified Risk Platform with a GenAI AI Assistant; SG SOC monitoring licence; divested Russia 2023. Question: *"How does the AI Assistant change analyst workflows for digital-risk and fraud hunting, and what does a Singapore-region deployment look like?"*
2. **Ensign InfoSecurity** — Connect with — agentic SOC / managed security, Singapore — **High** (SOC). T1: Asia's largest pure-play MSSP, Agentic SOC (GovWare 2025) with autonomous defenders and human oversight; Temasek-controlled; Infinities Lab AI red-teaming. Question: *"Where do your autonomous defenders stop and human analysts take over, and how does the Agentic SOC price against hyperscaler agentic stacks?"*
3. **Protos Labs** — Explore / pilot — agentic cyber threat intelligence, Singapore — **Med** (Threat Intel). T2: ex-Booz Allen founders; freemium agentic CTI platform launched RSAC 2026; AI agents that reason like human analysts; closest SG play to agent-security. Question: *"What is the engagement model for the freemium tier, and how do your agents' findings verify against analyst-reviewed intel?"*

Per-cluster leaders: Control-plane — Zenity (alt Onyx); SOC — TENEX.AI (alt Exaforce; **SG: Ensign/ST Engineering for APAC**); IAM — Oasis (alt Cymphony); Endpoint — Glow/Ent.AI (**SG: Flexxon for hardware-layer**); Offensive — Irregular (alt Dreadnode; **SG: ArmourZero for vuln mgmt**); LLM appsec — Oligo (alt Lasso; **SG: Vulcan**); Email — Adaptive Security (alt Outtake); GRC — Alice (alt OWASP ACS; **SG: Cyber Sierra, Resaro/AIDX for assurance**); DLP — Cyberhaven; Enablers — Cribl (alt Observo/SentinelOne; **SG: Group-IB for intel**); Cloud/infra — Native (alt Sysdig Secure AI; **SG: Horangi/Bitdefender Warden**); Services — Accenture (alt NopalCyber; **SG: Blackpanda for APAC IR**); ADR — Tenet (alt Capsule; Impart for API/LLM runtime); TPRM — Lema AI (alt Zania/Vendict)."""

appendix_b = """- **A Control-plane (29):** Zenity, Onyx, PANW AIRS, Cisco, Cyera, Reco, Noma, Britive ARC, Hush, NeuralTrust, Runlayer, Straiker, Zero Networks, Helmet, Neo, Trent AI, Operant AI, AIR Security, OpenLeash, Lumia, Arrakis, Oconee, Arcade, Check Point AI Defense Plane, Stacklok ToolHive, Archestra, Rein Security, Straiker Agentic Kill Switch, Rubrik
- **B SOC (36):** Google Cloud, Microsoft Project Perception, CrowdStrike Falcon IQ, TENEX.AI, Exaforce, eSentire Atlas, Sevii, Radiant Security (Cribl), Tidemark Intercept, Torq, Fig, Console (PANW), Peris.ai, ThreatBook, Embed, Sophos Fusion, Fortinet, Securonix, Stellar Cyber, Dropzone, Simbian, Crogl, Corma, 7AI, Kai, Prophet, Abstract, Surf AI, PRE, BlueVoyant, Qevlar, Cato, Tenable, **Ensign InfoSecurity, ST Engineering Cyber, NCS Group (Singtel)**
- **C IAM (16):** Oasis, Obsidian, SailPoint Fabric, 1Password, Astrix, ServiceNow/Veza, Willow, Multifactor, Agentic Fabriq, Entro, Oak, Token, Cymphony, Venice Security, C1, CrowdStrike Agentic IdP
- **D Endpoint (5):** Glow, Ent.AI, Bloom, **Flexxon (X-PHY), V-Key**
- **E Offensive (27):** Horizon3, Armadin, XBOW, RunSybil, Zafran, Bugcrowd Savant, Snyk Evo, ZeroPath, Novee, Astelia, Reclaim, Cogent, Furl, Scantist, Xora, Abliteration, Irregular, Dreadnode, Aslan, Prime Security, DryRun Security, Fabraix, ZioSec, Escape, Tuskira, MindFort, **ArmourZero**
- **F LLM appsec (18):** Microsoft MAI-Cyber-1-Flash, OpenAI Daybreak, Google Gemini 3.8 Flash Cyber, Varonis, Apiiro, WitnessAI, CodeRabbit, Backslash, Pillar, Mindgard, Aurascape, Lasso, SentinelOne-Prompt, Check Point-Lakera, Anthropic CCS, AIM Intelligence, **Vulcan (AIFT Group), cloudsineAI**
- **G Email (6):** Adaptive Security, AegisAI, IronScales, BeeSafe, Outtake, **HawkShield**
- **H GRC (26):** Alice, Discern, Reach, Living Security, JetStream, Cyber Sierra, Cyb3r Operations, AI Verify Foundation, IMDA-GovTech-Google, Geordie, Balance Theory, Veraify, Mimecast, Fravity, Primary, OWASP ACS, CSAI Foundation, Meta Muse, CSA Vetted Cyber-AI Access, Gambit, Eve, Aigentsphere, Copla, **Resaro, AIDX TECH, Knovel Engineering**
- **I DLP (4):** Cyberhaven, Above Security, Cloaked, Bonfy.AI (Kiteworks)
- **J Enablers (13):** Cribl, Realm, Hazmat, Mallory, Arize, Antithesis, Blackbird.AI, Observo AI (SentinelOne), QueryStory, Arga Labs, **Group-IB, StealthMole, Protos Labs**
- **K Cloud (7):** Native, Dawnguard, Cylake, Sysdig Secure AI, Kestrel, Frenos, **Horangi Cyber Security (Bitdefender)**
- **L Services (4):** Accenture Cyber.ai, Kyndryl, NopalCyber, **Blackpanda**
- **M ADR (10):** Sweet, HiddenLayer, Oligo, Tenet, Capsule, Manifold, CodeIntegrity, White Circle, Impart Security, Safebots
- **N TPRM (7):** Lema AI, Vendict, Zania, VISO TRUST (Protecht), HyperComply (SecurityScorecard), SafeBase (Drata), HelmGuard"""

doc = f"""# 🧭 AI-Native Cyber Horizon — Weekly Quadrant — 2026-09-14

**208 orgs tracked · 14 comparable-service clusters · 17 new this cycle — all Singapore-HQ'd (targeted scan)** (was 191 orgs on 2026-09-13)

---

## 1. Executive Summary

{exec_sum}

---

## 2. Cluster-by-Cluster Analysis

{cluster_a}

{cluster_b}

{cluster_c}

{cluster_d}

{cluster_e}

{cluster_f}

{cluster_g}

{cluster_h}

{cluster_i}

{cluster_j}

{cluster_k}

{cluster_l}

{cluster_m}

{cluster_n}

---

{movements}

---

## 4. Top Briefing Recommendations for the Week

{recs}

---

## 5. Appendix A — Where They Are (org — HQ city/country — cluster)

### ▲ = new this cycle (17 — Singapore targeted scan)

{sg_new}

### All tracked orgs (191 carried forward)

| Org | HQ city, country | Cluster |
|---|---|---|
{carried}

## Appendix B — Comparable-Service Clustering

{appendix_b}

---

*Source: ~/ai-cyber-horizon/catalogue/catalogue.csv (208 orgs). Signal tiers T1/T2/T3 applied per evidence strength; T3/PR-only items flagged. Previous report: 2026-09-13 (191 orgs). This edition: targeted Singapore scan across all 14 categories (2026-09-14). Interactive: reports/2026-09-14-quadrant.html (search now highlights every category with matches).*"""

open(OUT, 'w', encoding='utf-8').write(doc)
print("wrote", OUT, len(doc.splitlines()), "lines")
