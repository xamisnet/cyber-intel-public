# 🔭 AI-Native Cyber Horizon — 2026-08-20 · 16 findings

*Deep research edition for the enterprise CISO. Each finding was researched across the vendor's own site plus independent editorial/analyst sources. Signal tiers: **T1** = independent analyst/customer/benchmark validation; **T2** = organic editorial launch coverage / founder credibility / real research; **T3** = paid/sponsored/PR-only (treat with caution).*

---

## Executive Summary

- **The agent control-plane is coalescing into a distinct category.** Neo ($100M, a16z/Bessemer), Cyera's Agent Guardian, Oak's identity OS, and 1Password Privileged Access all shipped a "control plane over autonomous agents" this cycle — identity + data + access governance for agents that act, not just chat. Microsoft's stat frames the urgency: **≈80% of Fortune 500 companies run active AI agents, but only ≈10% have formal governance.**
- **AI-native endpoint security is funding-dense and duplicated.** Glow emerged at a **$1.2B valuation** on a $180M Series A (Sequoia), and Bloom Security (Palo Alto Networks veterans) raised $20M — two direct, stealth-exit endpoint-AI competitors arriving within weeks of each other. Expect consolidation.
- **Offensive security has gone autonomous and continuous.** Snyk Evo reached GA at Black Hat, Bugcrowd shipped Savant Pathseeker, and Escape (YC/Balderton) automates the full pentest lifecycle with AI agents. Red-teaming is shifting from periodic manual engagements to continuous, agent-driven testing.
- **Machine and agent identity is the new battleground.** 1Password built Privileged Access on its Apono acquisition with "zero standing privilege" for both human and AI identities; Oak raised $60M for an "identity OS"; Cyera's $1B Oasis acquisition pre-positioned agent-data control. Identity is where agent risk actually lands.
- **Stealth unicorns on pre-revenue-scale rounds.** Glow ($1.2B), Kai ($125M), and Neo ($100M) all emerged from stealth this cycle with seven-figure-plus early bookings and top-tier investor syndicates — the largest seed/early rounds in security we've tracked.
- **Established vendors used Black Hat to launch AI-native products.** Cato (Agentic Threat Prevention, post-Aim acquisition), Cyera (Agent Guardian), Snyk (Evo GA), Bugcrowd (Savant), and 1Password all timed major agent-security launches to this window.
- **Enterprise AI adoption is racing ahead of governance — and that gap is the market.** The consistent thesis across every vendor here: agents are already operating inside enterprises with standing, oversized human permissions; the vendors that govern, observe, and contain them are winning the cycle.
- **Two caution flags.** PRE Security's "awards" appear to be self-referential/paid recognition with no independent validation (**T3, marketing signal only**). And several stealth-exit traction claims (Kai's "Fortune 500" customers, Glow's "paying customers") are vendor-reported without named logos — treat as directional, not proof.

---

## Recommendations for the CISO

1. **Kai — agentic IT/OT SecOps (startup)** — *Connect with* — SOC / research · **High.** Kai claims Fortune 500-scale bookings and machine-speed agentic defense; worth a briefing to pressure-test its OT/IT coverage and MDR model. *Suggested question:* "Where does your agentic triage sit relative to our existing SIEM/SOAR, and what's the false-positive rate on fully autonomous containment?" Owning team: **SOC**.

2. **Glow — AI-native endpoint security (unicorn startup)** — *Explore / watch* — Endpoint / research · **Med.** A $1.2B endpoint-AI play with healthcare/retail/finance claims but no named logos yet. *Pilot scope:* put it on the endpoint shortlist for a second-half agent-exploit blocking bake-off against CrowdStrike AI / SentinelOne. Owning team: **Endpoint**.

3. **Neo — agentic software control-plane (startup)** — *Connect with* — SOC / appsec · **High.** SentinelOne veterans' $100M agent-control platform; bring to a research briefing on controlling agent tooling (MCP servers) before agents get broad enterprise access. *Suggested question:* "Which agent frameworks and MCP servers do you detect/control out of the box today?" Owning team: **SOC / appsec**.

4. **Oak — identity OS (startup)** — *Explore / watch* — IAM · **Med.** Ermetic founder Shai Morag's $60M identity-OS play; monitor as it matures and revisit quarterly. *Revisit trigger:* named enterprise deployments or Gartner MQ inclusion for machine-identity. Owning team: **IAM**.

5. **Bloom Security — AI-native endpoint (startup)** — *Explore / watch* — Endpoint / research · **Med.** Palo Alto veterans' $20M seed; watch how it differentiates from Glow. Revisit when it ships GA and discloses deployments. Owning team: **Endpoint**.

6. **AegisAI — AI email/phishing defense (startup)** — *Adopt / pilot* — SOC / email security · **High.** $36M Battery-led, ex-Google Gmail-securing founders; strong email-defense candidate. *Pilot scope:* 4–6 week inline email sandbox + phishing-kill pilot on the highest-phish risk user cohort, compared against Proofpoint/Abnormal baselines. Owning team: **SOC**.

7. **Escape — agentic red-teaming / LLM appsec (startup)** — *Explore / watch* — Appsec · **Med.** YC/Balderton-backed autonomous offensive security; shortlist for appsec's automated testing roadmap. Revisit for API/GraphQL and LLM-pentest GA coverage. Owning team: **Appsec**.

8. **Cyera Agent Guardian — agent data security (enterprise)** — *Connect with* — Data security / appsec · **High.** Cyera (≈$12B valuation, Snowflake as a partner) extending DSPM to agent data access; briefing is low-cost and high-value given the incumbent's enterprise presence. *Suggested question:* "How do you attribute an agent's data access back to the human/authorization that spawned it?" Owning team: **Data security**.

9. **Cato — Agentic Threat Prevention (enterprise)** — *Explore / watch* — Network / SOC · **Med.** Post-Aim acquisition, agent-security inside the SASE SPACE engine; relevant if you're a Cato customer or evaluating SASE consolidation. Revisit for third-party validation of its LLM-gateway efficacy. Owning team: **Network**.

10. **Snyk Evo — autonomous offensive security (enterprise)** — *Adopt / pilot* — Appsec / devsecops · **High.** GA autonomous AI pentesting + agent red-teaming; pilot against a contained set of developer apps and CI pipelines to measure genuine finding-removal vs. noise. Owning team: **Appsec**.

11. **Bugcrowd Savant Pathseeker — agentic pentest (enterprise)** — *Explore / watch* — Appsec / GRC · **Med.** Agentic continuous pentest with human validation; evaluate for continuous-compliance scanning (PCI/ISO) alongside traditional pentest cycles. Owning team: **GRC / appsec**.

12. **1Password Privileged Access — agent/IAM (enterprise)** — *Connect with* — IAM · **High.** Zero-standing-privilege for human + AI agents built on the Apono acquisition; strong fit if you already standardize on 1Password for secrets. *Suggested question:* "How does your agent privilege guard scope roles and validate declared intent before an agent action executes?" Owning team: **IAM**.

13. **Cribl AI Observability — AI usage/cost/telemetry (enterprise)** — *Adopt / pilot* — SOC / FinOps · **Med.** Real-time shadow-AI and token-cost visibility inside the AI Platform for Telemetry; pilot on your LLM gateway/agent telemetry to surface unsanctioned AI use and runaway token spend. Owning team: **SOC / FinOps**.

14. **Hazmat — agent runtime containment (OSS)** — *Adopt / pilot* — Appsec / devsecops · **Med.** Free, open-source OS-level containment for AI coding agents (Seatbelt/pf-based, TLA+ verified). *Pilot scope:* run dev-team coding agents inside Hazmat on Linux/macOS; validates containment before committing to commercial solutions. Owning team: **Devsecops**.

15. **Abstract — AI-native composable SIEM (startup)** — *Explore / watch* — SOC · **Med.** 380% ARR growth, 264% NRR, 3x valuation on the last round; a real "composable/streaming SIEM + in-stream AI detection" challenger. Revisit for named SOC deployments before POC. Owning team: **SOC**.

16. **PRE Security — AI-native Predictive SecOps (startup)** — *Explore / watch* — SOC / research · **Low.** Evidence is PR-only with self-referential "awards"; treat as low-signal. Revisit only if it gains independent editorial/analyst coverage or named deployments. Owning team: **Research**.

---

# The Findings

### Kai — Agentic SecOps / IT-OT — Startup (stealth-exit)
🔗 https://www.kai.security  ·  Stage: stealth-exit (Oct 2025)  ·  Signal: T2

**Value proposition:** Kai is an agentic AI security platform built to fight AI-enabled attacks, marketed as "deploy intelligence, not tools" — an agent layer that executes machine-speed defense and response across an organization rather than shipping discrete point tools. Positioned for enterprises whose IT+OT attack surface outpaces human SOC staffing. Emerged from stealth in just ≈10 months from first line of code.

**Funding / commercial context:** $125M in total funding, co-led by Evolution Equity Partners and N47, emerging from stealth with multiple large customers and **seven-figure+ bookings** and pipeline (vendor-reported, names unverified). Founded in 2025 by **Tal Antova** and **Giovanni Bolzoni** — the founders of Claroty/SecurityMatters (ICS/OT security), a pedigree that anchors its OT-heavy positioning. San Jose, CA-based.

**Innovative AI application:** An autonomous agentic layer that both detects and *executes* response at machine speed — the explicit pitch is out-pacing human-reaction-time defense against AI-enabled attackers, applied across both IT and OT environments (novel because OT has traditionally resisted autonomous automation).

**Emerging category signal:** Agentic SOC / autonomous detection-and-response — **category-defining** ambition (early mover in agentic IT+OT SecOps).

**Traction / proof points:** Seven-figure bookings and "multiple large customers" including claimed Fortune 500 adoption; covered by SecurityWeek and BankInfoSecurity at launch. Named logos not disclosed — treat traction as directional (T2).

**Why it matters to a CISO:** Reduces mean-time-to-respond across IT and (notably) OT, where agentic automation has lagged; a serious early contender for machine-speed autonomous defense against AI-enabled attacks.

---

### Glow — AI-native endpoint security — Startup (unicorn)
🔗 https://glow.io  ·  Stage: stealth-exit / Series A  ·  Signal: T2

**Value proposition:** Glow is an AI-native endpoint security platform built to stop AI-driven attacks, including malicious AI agents, AI-enabled exploits, and an AI-resilient replacement for traditional endpoint detection and response. Targets mid-market and enterprise wanting an endpoint layer designed for AI-era threats rather than retrofitted AV/EDR.

**Funding / commercial context:** **$180M Series A at a $1.2B valuation**, led by Sequoia with Cyberstarts, Greenoaks, and Redpoint (total funding ≈$255M). Founded by **Roi Tiger** (Meta/WhatsApp security lead), **Omer Singer** (ex-Snowflake head of AI security research), and **Ophir Arie** (Claroty). Among the largest Series A rounds in security history.

**Innovative AI application:** Uses AI models directly in the detection pipeline to identify and block novel, polymorphic and AI-generated threats, with a security-agent capability to autonomously remediate — an endpoint architecture designed from scratch for AI-era adversarial behavior.

**Emerging category signal:** AI-native endpoint security / AI-explainability on the host — **category-defining** attempt in the most funding-dense segment of this cycle.

**Traction / proof points:** Paying customers claimed across healthcare, retail, and finance; extensive early funding coverage (Help Net Security, cybersecuritytribe, Dealroom). Named logos not disclosed — vendor-reported traction (T2).

**Why it matters to a CISO:** Addresses the emerging class of on-host AI agents and AI-generated malware that legacy EDRs are not built to detect; a $1.2B signal that endpoint incumbents are vulnerable on the AI axis.

---

### Neo — Agentic software control-plane — Startup
🔗 https://neo.ai  ·  Stage: stealth-exit / Series A  ·  Signal: T2

**Value proposition:** Neo is an "agentic software control layer" that secures, governs, and controls AI agents and the tooling they rely on (notably MCP servers) as they run inside the enterprise. Thesis: traditional security tools were never designed for autonomous software that reasons, makes decisions, and acts in enterprise systems, so a dedicated control plane is required.

**Funding / commercial context:** **$100M** total — a $25M seed led by a16z and a $75M Series A led by a16z with Bessemer Venture Partners (per a16z) / other sources. Founded by **Nick Warner** (former SentinelOne president & COO who led the 2021 IPO), **Shlomi Salem** (SentinelOne), and **Eran Shirazi** (EasySend). Angels include Wiz co-founder & CEO Assaf Rappaport, ex-Wiz Merav Bahat, Talon/Argus founder Ofer Ben-Noon, and former NBA player Zaza Pachulia. New York-based.

**Innovative AI application:** A control plane purpose-built for agentic software — visibility into what agents are doing, control over the MCP/tooling layer through which they act, and governance that legacy EDR/EPP cannot apply to autonomous reasoning software.

**Emerging category signal:** Agent control-plane / agent security platform (ASP) — **category-defining**; sits alongside Cyera Agent Guardian and 1Password as the cycle's core new category.

**Traction / proof points:** No named customers disclosed at launch; signal rests on founder credibility (SentinelOne IPO) + top-tier syndicate (a16z, Bessemer) + editorial coverage (Calcalist, TechCrunch, citybiz). Pre-revenue traction unverified (T2).

**Why it matters to a CISO:** Agents operating through MCP servers are a fast-growing, uncontrolled attack surface; Neo represents the emerging dedicated-control-plane answer before agents get broad enterprise access.

---

### Oak — Identity OS — Startup
🔗 https://oak.security  ·  Stage: stealth-exit / seed  ·  Signal: T2

**Value proposition:** Oak is an "identity OS" — an AI-native, unified identity management and security layer built for the machine-and-agent identity era, designed to secure every identity (human, machine, AI agent) in the enterprise. Aimed at IAM/security teams drowning in fragmented identity tooling and the explosion of non-human identities.

**Funding / commercial context:** **$60M seed**, co-led by **Accel, Greylock, and CRV** (SecurityWeek/TechCrunch). Founded by **Shai Morag** — founder & former CEO of Ermetic, which sold to Tenable for ≈$240M — alongside **Tal Marom** (ex-Ermetic). The company has a GA product and disclosed enterprise client deployments (names unverified).

**Innovative AI application:** Uses AI to automate identity discovery, risk classification, and policy across humans *and* non-human/AI identities — treating agent identities as first-class subjects rather than an afterthought bolted onto legacy IGA.

**Emerging category signal:** AI-native identity / machine-identity governance — **category-defining** aspiration in the machine-and-agent identity battleground.

**Traction / proof points:** GA product, disclosed enterprise deployments (unverified names), strong founder pedigree (Ermetic→Tenable exit), top-tier seed syndicate, TechCrunch + SecurityWeek editorial coverage. (T2)

**Why it matters to a CISO:** Non-human and agent identities now outnumber humans and are the primary lateral-movement vector; Oak targets that gap with a modern identity OS rather than legacy IGA.

---

### Bloom Security — AI-native endpoint — Startup
🔗 https://bloomsecurity.ai  ·  Stage: stealth-exit / seed  ·  Signal: T2

**Value proposition:** Bloom Security is an AI-native endpoint security startup from Palo Alto Networks veterans, focused on securing endpoints against AI-driven threats — with an explicit angle on **controlling AI agents running on endpoints** and defending against AI-enabled attacks. Directly competitive with Glow in the emerging AI-endpoint category.

**Funding / commercial context:** **$20M seed**, led by Glilot Capital with Ten Eleven and (per some sources) Okta Ventures; Y Combinator-backed in a prior cycle. Founded by Palo Alto Networks veterans with backgrounds across **Dig Security** (bought by Palo Alto for a reported $350M), **Demisto** (bought by Palo Alto for ≈$560M), and **Segasec**. CPO **Ofir Balassiano** and other ex-PANW leaders.

**Innovative AI application:** AI-native detection on the endpoint with a control/containment layer for AI agents — applying LLM-based detection to identify and stop AI-generated malware and to govern agent activity at the host, rather than only the network/cloud layer.

**Emerging category signal:** AI-native endpoint security / agent control at the host — **category-defining** competitor to Glow in this cycle's most crowded segment.

**Traction / proof points:** No named customers disclosed; signal rests on strong PANW-veteran pedigree (Demisto/Dig exits) + funding coverage (theDissentsf, ynet, Business Insider). Pre-revenue traction unverified (T2).

**Why it matters to a CISO:** Same high-value endpoint-AI problem as Glow but with a control-plane angle on agents; the direct duplication of this segment is itself a signal to watch consolidation.

---

### AegisAI — AI email / phishing defense — Startup
🔗 https://aegisai.com  ·  Stage: Series A  ·  Signal: T2

**Value proposition:** AegisAI is an AI-first email and phishing defense platform that detects and automatically contains BEC (business email compromise) and AI-generated phishing that evades traditional Secure Email Gateways (SEGs). Targets security teams needing a modern, AI-driven replacement for Proofpoint/Mimecast and defense-in-depth against novel phishing.

**Funding / commercial context:** **$36M Series A**, led by **Battery Ventures** (total ≈$49M). Founded by **Cy Khormaee** and **Ryan Luo** — former Google security executives who previously secured Gmail and founded a prior phishing-security company. San Francisco-based.

**Innovative AI application:** Purpose-built AI/LLM models for email threat detection, including automatic inline containment of AI-crafted phishing and BEC — applying ML where legacy SEGs' signature and heuristics approaches fail on novel, personalized attacks.

**Emerging category signal:** AI-native email security / BEC defense — **incremental-to-defining** within the established email-security category (vs. Abnormal, Check Point Harmony, etc.), but with strong AI-specific differentiation.

**Traction / proof points:** "Dozens of customers" per TechCrunch (names unverified), strong founder credibility (secured Gmail; prior exit), Battery-led round, TechCrunch editorial coverage. (T2)

**Why it matters to a CISO:** Email remains the top initial-access vector, and AI-generated phishing is outpacing SEGs; AegisAI offers an AI-native alternative that directly attacks this costliest risk.

---

### Escape — Agentic red-teaming / LLM appsec — Startup
🔗 https://escape.tech  ·  Stage: Series A (YC-backed)  ·  Signal: T2

**Value proposition:** Escape is an "offensive security engineering" platform that replaces legacy scanners and manual pentesting with **AI agents that discover, test, and remediate vulnerabilities directly in engineering workflows** — including API/GraphQL and LLM-application security. Pitched at "teams that are 100x outnumbered," it brings continuous autonomous offensive testing into the SDLC.

**Funding / commercial context:** **$18M (€15.4M) Series A**, led by **Balderton Capital**; Y Combinator-backed. Founded in 2020 (YC W23) by **Tristan Kalos** (CEO) and **Antoine Carossio** (CTO), both Forbes 30 Under 30 alumni and YC primary-partner-backed. French-founded.

**Innovative AI application:** Autonomous AI agents that perform the full offensive-security lifecycle — discovery, exploitation testing, and automated remediation — with specific coverage for GraphQL/API and LLM attack surfaces, shifting from periodic human pentests to continuous agent-driven testing.

**Emerging category signal:** Agentic red-teaming / autonomous offensive security — **category-defining** in the pentest-automation segment (aligned with Snyk Evo and Bugcrowd Savant).

**Traction / proof points:** "Trusted globally" with multi-region presence; YC pedigree, Balderton Series A, and EU-startup/iris.vc editorial coverage. Named enterprise logos unverified (T2).

**Why it matters to a CISO:** LLM and API attack surfaces are growing faster than pentest capacity; autonomous offensive agents offer continuous coverage and a direct answer to the security-teams-outnumbered problem.

---

### Cyera Agent Guardian — Agent data security — Enterprise
🔗 https://cyera.io  ·  Stage: vendor launch (Black Hat 2026)  ·  Signal: T1

**Value proposition:** Cyera Agent Guardian extends Cyera's DSPM/data-security platform to **govern what AI agents can access and do with data** — discovering agents, controlling their data access and actions, and attributing agent behavior to authorization — so enterprises can let agents work without leaking or misusing sensitive data. Built on Cyera's post-≈$1B Oasis acquisition.

**Funding / commercial context:** Cyera is a **market leader in DSPM** at a **≈$12B valuation** after a $600M+ Series E (total raised >$2.3B), backed by Coatue, Sequoia, Accel, GV, etc., with **Snowflake as a partner/investor**. Agent Guardian is a new product line launched at Black Hat 2026, following the Oasis acquisition that brought agent-control technology.

**Innovative AI application:** Agent-to-data governance — discovering autonomous agents, enforcing data-access policies on their actions, and mapping agent data behavior back to human authorization, using AI to detect anomalous agent access.

**Emerging category signal:** Agent data security / DSPM-for-agents — **category-defining** extension of DSPM into the agent-control plane; part of the coalescing agent-control category (with Neo, Oak, 1Password).

**Traction / proof points:** Cyera's scale (≈$12B valuation, 10x growth claims, Snowflake partnership) and established enterprise presence constitute the strongest signal in this cycle; Agent Guardian specifically is launch-stage with limited independent validation yet. T1 overall (incumbent + named enterprise partner).

**Why it matters to a CISO:** Agents are the new data-exfiltration path; Agent Guardian governs the data-access layer, the highest-risk part of agent enablement, from an incumbent you can actually buy and deploy today.

---

### Cato Networks — Agentic Threat Prevention — Enterprise
🔗 https://www.catonetworks.com  ·  Stage: vendor launch  ·  Signal: T2

**Value proposition:** Cato's Agentic Threat Prevention, delivered in its SASE-based **SPACE engine**, adds an AI-agent security layer — including an LLM gateway and protection against AI/agent-driven threats — to its unified SASE + security platform. Targets Cato enterprise customers wanting agent security inside their existing network stack without point products.

**Funding / commercial context:** Cato Networks is a mature private SASE leader with **≈$415M ARR** (per 650Group) and over 2,500 enterprise customers. It **acquired Aim Security (LLM/agent security)** in September 2025 for a reported ≈$220M, folding its tech into Cato's agent-security roadmap. Launch-stage feature within an established vendor.

**Innovative AI application:** Converging agent/LLM security into a SASE-delivered engine — an LLM gateway plus agent-threat detection running in the SPACE engine, so AI security is enforced inline on the network rather than as a separate agent.

**Emerging category signal:** Agent security inside SASE / LLM gateway — **incremental-to-defining**; established-vendor catch-up into the agent-control category via acquisition (Aim).

**Traction / proof points:** Cato's scale and ARR are strong; the Agentic Threat Prevention launch is covered by ChannelInsider/editorial, but the specific feature is new with limited independent validation yet. T2 (vendor scale + acquisition context).

**Why it matters to a CISO:** If you run Cato SASE, agent security can ride the existing stack instead of new tooling — but validate its LLM-gateway efficacy independently before trusting it as a control.

---

### Snyk Evo — Autonomous offensive security — Enterprise
🔗 https://snyk.io  ·  Stage: GA (Black Hat 2026)  ·  Signal: T2

**Value proposition:** Snyk Evo is the **generally-available version of Snyk's autonomous offensive-security agent** — an AI agent that performs penetration testing, agent red-teaming, and autonomous security testing in CI, designed to remove manual effort and catch vulnerabilities developers and scanners miss. Targets appsec teams on Snyk's existing developer platform.

**Funding / commercial context:** Snyk is a mature enterprise AppSec platform (valued ≈$7.4B at its peak; >1,000 enterprise customers across Fortune 500). Evo reached **general availability at Black Hat 2026** after a beta, expanding its earlier "AI-powered" capabilities into autonomous red-teaming and agent testing.

**Innovative AI application:** An autonomous AI offensive-security agent that plans and executes penetration tests and agent red-teaming within the developer workflow and CI — turning pentest into a continuous, AI-driven CI check rather than a periodic manual engagement.

**Emerging category signal:** Autonomous offensive security / AI pentest — **category-defining** within AppSec; directly alongside Escape and Bugcrowd Savant in this cycle's offensive-automation theme.

**Traction / proof points:** Enterprise platform scale + GA status at Black Hat; covered by Help Net Security/Security Boulevard. Evo-specific customer validation still emerging post-GA. T2.

**Why it matters to a CISO:** Continuous AI red-teaming inside CI closes the gap between release cadence and manual pentest coverage, and is a concrete way to operationalize AI in AppSec rather than just talk about it.

---

### Bugcrowd — Savant Pathseeker — Enterprise
🔗 https://www.bugcrowd.com  ·  Stage: vendor launch  ·  Signal: T2

**Value proposition:** Bugcrowd Savant Pathseeker is an **agentic, continuous pentest** capability that runs AI agents to discover and test attack paths on an ongoing basis, with **human (crowd/researcher) validation** of findings to filter noise. Targets organizations that want pentest continuity between periodic engagements, without drowning in agent-generated false positives.

**Funding / commercial context:** Bugcrowd is a mature crowdsourced-security / Pentest-as-a-Service vendor (unicorn-status private company, backed by General Catalyst, Rally, etc.). Savant Pathseeker launched as part of its Savant AI platform; launched ~July 2026.

**Innovative AI application:** Agentic attack-path discovery (not just point-in-time scanning) with a **human-validation loop** — the explicit design choice that differentiates it from fully-autonomous agents by keeping a security researcher in the loop to confirm and contextualize findings.

**Emerging category signal:** Agentic continuous pentest / hybrid human+AI offensive security — **category-defining** middle path between manual pentest and full autonomy (vs. Snyk Evo, Escape).

**Traction / proof points:** Bugcrowd's crowd platform scale; launch covered by Help Net Security/MSSP Alert/editorial. Pathseeker-specific deployments unverified. T2.

**Why it matters to a CISO:** Continuous attack-path coverage with human validation addresses the pentest-coverage gap while avoiding the trust problem of fully-autonomous agent findings — a pragmatic bridge for GRC/compliance.

---

### 1Password — Privileged Access / AI-agent IAM — Enterprise
🔗 https://1password.com  ·  Stage: vendor launch (Jul 28, 2026)  ·  Signal: T2

**Value proposition:** 1Password Privileged Access extends the **Unified Access** platform into **Privileged Access Management (PAM)** with **zero standing privilege** for both human and AI-agent identities — provisioning just-in-time, task-scoped access to cloud, database, and Kubernetes infrastructure and deprovisioning it automatically. Includes **AI Agent Privilege Control** that scopes agent roles and validates declared intent against actual actions. Built on the Apono acquisition (joined June 2026).

**Funding / commercial context:** 1Password is a mature identity-security leader (>150k business customers). This launch follows the **acquisition of Apono (just-in-time access)** in June 2026; the PAM product is built directly on Apono's engine. Launch covered by 1Password press + business-wire reprints (lasvegassun).

**Innovative AI application:** Agent-native privilege governance — every agent gets a distinct identity and task-scoped role, provisioned at request time, and the platform **validates declared intent against real-time actions**, restricting or revoking access if an agent deviates before the action executes.

**Emerging category signal:** Zero-standing-privilege for agents / agent PAM — **category-defining** in the agent-IAM segment; 1Password is a mainstream vector for bringing agent governance into existing identity estates.

**Traction / proof points:** 1Password's installed base and Apono's proven JIT engine; launch-stage product. Independent analyst validation of the new PAM still pending; press is vendor-sourced. T2 (established vendor + acquisition context).

**Why it matters to a CISO:** Agents inherit oversized human permissions by default; zero-standing-privilege for agents directly shrinks the agent-attack surface using a vendor you likely already trust for secrets.

---

### Cribl — AI Observability — Enterprise
🔗 https://cribl.io  ·  Stage: vendor launch  ·  Signal: T2

**Value proposition:** Cribl AI Observability adds **real-time visibility into AI usage, token cost, and shadow-AI** across the enterprise via the **AI Platform for Telemetry** — letting security and platform teams see which AI tools/agents are in use, how much they cost, and where risk lives, without the LLM provider being the source of truth. Targets Cribl's large log-streaming customer base.

**Funding / commercial context:** Cribl is a mature observability-data vendor (≈$400M ARR range, backed by Sequoia, Greylock, etc., one of the fastest-growing infrastructure startups). AI Observability launched on its AI Platform for Telemetry; real-time (vs. periodic) token/usage analytics is the differentiation.

**Innovative AI application:** An AI "router layer" that captures and correlates AI usage, spend, and risk in real time — giving visibility into shadow AI and agent activity that cloud providers' native dashboards don't expose, plus policy/cost controls.

**Emerging category signal:** AI usage/cost/risk observability — **incremental-to-defining** new product line; rides the "80% of F500 use agents, 10% govern them" gap that the whole cycle targets.

**Traction / proof points:** Cribl's installed base of large enterprises; launch covered by Cribl press + industry media. AI Observability is launch-stage with limited independent validation yet. T2.

**Why it matters to a CISO:** Shadow AI and agent token-spend are an uncontrolled risk and cost center; AI observability surfaces unsanctioned AI use from the telemetry layer you already run.

---

### Hazmat — Agent runtime containment — Open Source
🔗 https://github.com/dredozubov/hazmat  ·  Stage: OSS  ·  Signal: T2

**Value proposition:** Hazmat is an **open-source tool that runs AI coding agents inside OS-level containment** on macOS and Linux — using Seatbelt/pf and a hardened launch environment so that agents can browse, edit, and execute without unrestricted access to your machine, secrets, or network. Includes built-in time-machine-style backup (Kopia) and is **formally verified with TLA+**. Targets developers who want to use AI coding agents without trusting them with the host.

**Funding / commercial context:** Open-source project by **Dmitrii (dredozubov)**, backed by **Y Combinator's open-source cohort (OFC)**. No commercial funding; MIT-style OSS. Supports 8 agent harnesses (Aider, Gemini CLI, Claude Code, Cline, etc.).

**Innovative AI application:** OS-level sandboxing for coding agents — a novel approach where the *entire agent execution context* (filesystem, network, binaries) is isolated in a verifiable, formally-specified containment layer, so agent actions are constrained regardless of the agent's own safety training.

**Emerging category signal:** Agent runtime containment / sandboxing for autonomous coding agents — **category-defining OSS** in the agent-supply-chain-and-runtime segment.

**Traction / proof points:** Covered by Help Net Security and other editorial; a live GitHub OSS project with active use. Adoption metrics/star counts unverified at time of writing. T2 (editorial + OSS + formal verification).

**Why it matters to a CISO:** AI coding agents are a top tooling-risk surface with access to source, secrets, and network; Hazmat offers a free, verified containment layer for dev teams before commercial agent-security matures.

---

### Abstract — AI-native composable SIEM — Startup
🔗 https://www.abstract.security  ·  Stage: Series A extension  ·  Signal: T2

**Value proposition:** Abstract Security is the "pioneer of **composable security operations**" — an alternative to monolithic SIEM that streams data to open systems and runs **AI/in-stream threat detection** where data lives, avoiding the cost and latency of dumping everything into one platform. Targets enterprises tired of legacy SIEM bill-and-everything-into-one-platform models.

**Funding / commercial context:** **$25M Series A extension**, co-led by Cheyenne Ventures and Atlantic Vantage Point, with Munich Re Ventures (prior lead), Crosslink, and Rally. Brings total funding to **nearly $50M at three times prior valuation** after a year of **380% ARR growth, 264% net revenue retention, and tripled customer base** (vendor-reported, reported by Dealroom + PRNewswire). Founded 2023 by veterans of ArcSight, Bank of America, Mandiant, and Palo Alto Networks; CEO Colby DeRodeff.

**Innovative AI application:** **In-stream AI detection** — running LLM/ML-based threat detection on the data pipeline itself ("Astro AI" across SOC workflows) instead of after data lands in storage, enabling real-time detection at lower cost than centralized-SIEM analysis.

**Emerging category signal:** Composable/streaming SIEM + in-stream AI detection — **category-defining** challenger to legacy SIEM (alongside Panther, etc.), with AI as the detection engine.

**Traction / proof points:** 380% ARR growth, 264% NRR, tripled customer base, 3x valuation on the round, Series-A extension covered by Dealroom/PRNewswire. Named customer logos unverified; metrics vendor-reported. T2 (strong traction but self-reported).

**Why it matters to a CISO:** A real alternative to SIEM cost/data lock-in with AI-native in-stream detection — worth watching as SOC-modernization pressure builds against incumbent SIEM spend.

---

### PRE Security — AI-native Predictive SecOps — Startup
🔗 https://www.presecurity.ai  ·  Stage: startup / product cycle  ·  Signal: T3 ⚠️

**Value proposition:** PRE Security markets an AI-native "Predictive SecOps" platform that combines agentic SOC automation, threat intelligence, and AI-assisted triage to predict and neutralize threats before impact. Targets SOCs wanting an AI copilot for triage and response.

**Funding / commercial context:** No independent funding/round data corroborated in this research. Product cycles are announced via press releases with **awards (Hacker News "Launch YC"-style and "Cybersecurity Excellence" awards) that appear self-referential or paid-recognition** rather than independent analyst validation.

**Innovative AI application:** Agentic SOC automation with predictive triage — an AI-first approach to alert triage and response orchestration, but without independently verifiable technical detail or customer evidence surfaced in this cycle.

**Emerging category signal:** AI-native Predictive SecOps / agentic SOC copilot — aspirational but **derivative**; the agentic-SOC category is already populated by stronger-signal players this cycle.

**Traction / proof points:** No independent editorial, named customers, funding, or analyst validation found. The "awards" carry no verifiable third-party rigor. **Marketing signal only — T3, treat with caution.**

**Why it matters to a CISO:** Low-evidence vendor in a crowded agentic-SOC space — the primary value of this finding is as a **cautionary example**: filter out award-laden, PR-only AI-security vendors before they consume evaluation cycles.

---

*Compiled 2026-08-20. All funding figures and valuations as reported by the cited sources; vendor-claimed traction without named logos is flagged as unverified. Signal tiers: T1 = independently validated; T2 = editorial/founder/research-backed; T3 = PR/marketing only.*
