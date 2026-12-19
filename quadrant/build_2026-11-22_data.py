#!/usr/bin/env python3
"""Build 2026-11-22 weekly quadrant data from the previous report + new finds."""
import json, copy

PREV = 'reports/2026-11-15-quadrant-data.json'
OUT = 'reports/2026-11-22-quadrant-data.json'

d = json.load(open(PREV))

# ---- 13 genuinely-new orgs (Escape ACH-0470 is a duplicate of existing "Escape") ----
new_orgs = {
 'A': [
  dict(name='Verosecurity', hq='Tel Aviv, Israel / New York, NY, USA', tier='visionary', signal='T2',
       size='Startup (seed)', x=38.0, y=80.0,
       note='AI Security Engineering platform with an AI Runtime Governor that converts security goals into enforced controls across AI agents, tools and infrastructure. $11M seed ($11M, Nov 18, 2026, led by TLV Partners with GTM Capital, Maple Capital). Blocks risky actions at runtime, maps to OWASP Agentic Top 10 / MITRE ATT&CK / EU AI Act / ISO 42001 / HIPAA; integrates CrowdStrike, Intune, Okta, GitHub, Slack; hybrid + on-prem. Founded 2025 by Elad Tessler (IDF 8200 alumni). Launched AISecurityEngineering.org (259-topic learning roadmap). Claims unnamed Fortune 500 customers. Signal T2 (VentureBeat Nov 18; TLV backing; novel "AI Security Engineering" category).'),
  dict(name='Metano', hq='San Jose, CA, USA', tier='visionary', signal='T2',
       size='Startup (seed)', x=36.0, y=78.0,
       note='AI agent runtime security / control-plane. Emerged from stealth Nov 19, 2026 with $12M seed led by Sierra Ventures (with Correlation Ventures, High Alpha, 360 ONE). Unifies agent discovery, context-aware threat detection and real-time enforcement across endpoints, cloud and SaaS. Core innovation: Hive, a real-time graph linking agent tasks/identities/tools/actions to catch behavioral anomalies pre-breach. MARS Labs research arm on malicious agent skills, compromised dependencies, MCP vulnerabilities. Founded 2025 by Neelima Rustagi and Ratnesh Pandey (ServiceNow/Zscaler/PANW/FireEye/Microsoft). No named customers yet. Signal T2 (SiliconANGLE, Dealroom, Unite.ai, multiple outlets).'),
 ],
 'B': [
  dict(name='Loom Security (CINQUE)', hq='Lawrence, KS, USA', tier='niche', signal='T2',
       size='Startup (seed)', x=30.0, y=70.0,
       note='CINQUE — AI-native Unified Security Posture Observability that sits above the existing stack (SIEM/EDR/IAM/DLP/DSPM) and correlates identity, device, network, application and data across the user journey to detect persona anomalies (stolen logins, rogue service accounts, misbehaving AI agents). ~$1.85M seed; founded Apr 2024 by Chuck Crawford (ex-CISO). CRN 2026 Stellar Startup (Security). Channel-first via MSP/MSSP. Signal T2 (CRN recognition; founder CISO background; top-of-stack correlation, no forklift upgrade).'),
  dict(name='Sovera Security', hq='Copenhagen, Denmark', tier='niche', signal='T3',
       size='Startup (pre-seed)', x=22.0, y=72.0,
       note='AI-native sovereign MDR. Agents do primary analysis, humans are the safety net (reversed human-led SOC). Runs GPUs in its own data center for full European data/operational sovereignty. ~$610K (€535K) from Danish EIFO; founded 2025 by Søren Laustrup (ex-LogPoint founder). Targets regulated European enterprises/CI. Public launch June 2026. Signal T3 (small round, no named customers; sovereignty angle genuine for EU).'),
  dict(name='CyberKord', hq='Milan, Italy', tier='niche', signal='T2',
       size='Startup (pre-seed)', x=24.0, y=74.0,
       note='AI-native SOAR / digital-twin IT operations. Builds a Digital Twin of infrastructure from existing alerts (EDR/SIEM/tickets/Slack), re-scores findings against the live environment, simulates fixes on the twin, then applies corrective action autonomously or with approval. Full audit trail; configurable autonomy. €2.7M pre-seed (360 Capital, Plus Partners, Addendum, Vento/Exor), founded 2026, 4-person team. Targets EU manufacturing/tech/healthcare/telecom. Signal T2 (Vestbee/Tech.eu/Dealroom; 360 Capital).'),
  dict(name='Extrordinas', hq='El Segundo, CA, USA', tier='niche', signal='T2',
       size='Startup (pre-seed)', x=26.0, y=66.0,
       note='End-to-end AI-powered incident response: one-click data collection, investigation of BEC/ransomware/insider/cloud-identity compromise, and stakeholder reporting using LLMs + agentic AI. $1.5M pre-seed (Nov 19, 2026); founded Aug 2025 by Jai Musunuri (ex-CrowdStrike Director of IR) and Clark Harshbarger (ex-FBI special agent). Targets IR firms, MSPs, MSSPs and enterprises. Signal T2 (practitioner-cred founder team; angel-only, no logos yet).'),
  dict(name='BlinkOps (BlinkOS)', hq='Tel Aviv, Israel / Austin, TX, USA', tier='established', signal='T2',
       size='Mid-market (Series B)', x=68.0, y=60.0,
       note='BlinkOS — a secure operating system for agentic security operations, unifying agents/context/execution across the enterprise stack: Blink Control Plane for an agentic security workforce, scoped credential-less agents, deterministic workflow enforcement, 30k+ integrations. $100M+ raised ($50M Series B, O.G. Venture Partners/Lightspeed/Hetz/Vertex); founded 2021 by Gil Barak & Zion Zatlavi (Secdo → PANW 2018). Fortune Cyber 60 2025/26; Azure Marketplace. Signal T2/T3 (PR-primary launch; Fortune Cyber 60 + $100M + SecurityWeek Series B coverage = T2).'),
 ],
 'C': [
  dict(name='Endeem', hq='Seattle, WA, USA', tier='niche', signal='T2',
       size='Startup (pre-seed)', x=22.0, y=66.0,
       note='AI agent identity / access control. Discovers agent activity, enforces identity-based access policies, gives agents distinct identities + audit trails (closes the "agents borrow human credentials" gap). $2.5M oversubscribed pre-seed (Beta Boom + Auriga Cyber Ventures, Treeo VC); emerged from stealth Nov 19, 2026; founded 2025. No named customers. Signal T2 (oversubscribed pre-seed; real identity gap).'),
 ],
 'E': [
  dict(name='Terra Security', hq='New York, NY, USA / Tel Aviv, Israel', tier='leader', signal='T2',
       size='Startup (Series A)', x=66.0, y=76.0,
       note='Agentic AI + human-in-the-loop continuous pentesting — a swarm of autonomous agents simulates attacks across web/API/network/cloud aligned to code changes; human pentesters validate. Terra Portal agentic gateway (Mar 2026). $38M total ($30M Series A Felicis/Dell Technologies Capital/SVCI; $8M seed SYN Ventures). Founded 2024 by Shahar Peled & Gal Malachi. SOC 2 Type II, CREST; Gerhard Eschelbeck (ex-Google CISO) on board; Fortune 500 customers; CrowdStrike/AWS Accelerator 2025 winner. Signal T2 (SecurityWeek; Felicis/Dell; Fortune-500 logos).'),
  dict(name='Xint (by Theori)', hq='Austin, TX, USA', tier='leader', signal='T1',
       size='Startup (growth)', x=80.0, y=86.0,
       note="Theori's AI Hacker — autonomous AI pentesting that continuously probes web/API/cloud/infra and finds zero-days at machine speed. Found nginx2root (critical NGINX RCE CVE, Nov 18 2026), plus Linux-kernel and Java vulns. DARPA-funded (AIxCC). Customers: Samsung (formal adoption), Microsoft, Google, Okta, Meta. 40+ DEF CON-tier engineers; Brian Pak (9x DEF CON CTF champion). Signal T1 (Forbes/Wired/ZDNet/SC Media on nginx2root; DARPA; Fortune-500 logos; real CVEs)."),
  dict(name='Calif', hq='Sunnyvale, CA, USA', tier='visionary', signal='T1',
       size='Services firm (bootstrapped)', x=56.0, y=88.0,
       note='Elite offensive-AI R&D boutique (Thai Duong of BEAST/CRIME/POODLE; Michal Zalewski/lcamtuf). AI-assisted vulnerability research & red teaming. Discovered a critical Java vuln using GPT-6 Cyber (Forbes Nov 18) and a critical AWS CDK vuln (Oct 2026). Customers: Google, Anthropic, OpenAI, CoreWeave, Wiz, Cursor. Bootstrapped, project-based. Signal T1 (Forbes/NYT coverage; Big-Tech AI customers; legendary researchers).'),
 ],
 'H': [
  dict(name='Fortress Command Platform', hq='Orlando, FL, USA', tier='established', signal='T2',
       size='Mid-market', x=70.0, y=54.0,
       note='AI-native C-SCRM (cyber supply-chain risk management). Fortress Command Platform (launched Nov 18, 2026) uses AI agents to triage supply-chain risk, prioritize remediation, and maintain continuous compliance with NERC CIP, CMMC, NIST SP 800-171, EU NIS2. Fortress InfoSec (est. 2013, ~100 people) serves 8 of top 10 US investor-owned utilities + DoD contractors; CMMC L3. Signal T2 (Industrial Cyber; 8/10 IOUs; 13-yr track record).'),
 ],
 'K': [
  dict(name='Applied Compute (Palo Alto Networks)', hq='San Francisco, CA, USA', tier='leader', signal='T1',
       size='Enterprise (acquired)', x=86.0, y=82.0,
       note='Secure open-weight AI training/inference — enterprises train/adapt/deploy models with security built in (cloud or sovereign). Acquired by Palo Alto Networks for $4.5B cash (Nov 18, 2026); ~$100M ARR, $350M raised at $3.25B (Elad Gil, A.Capital, Lightspeed); founded May 2025 by ex-OpenAI researchers. Customers: DoorDash, Cognition/Devin, Microsoft, NVIDIA. PANW will use it to build AI models that supervise other AI systems for security. Signal T1 (WSJ/Reuters/Bloomberg; $4.5B deal; Fortune-500 logos).'),
 ],
}

# collision-check + nudge
def place(clid, org):
    cluster = [c for c in d['clusters'] if c['id'] == clid][0]
    used = {(round(o['x'],2), round(o['y'],2)) for o in cluster['orgs']}
    k = 0.0
    while (round(org['x']+k,2), round(org['y'],2)) in used:
        k += 0.3
        if k > 5:
            break
    org['x'] = round(org['x']+k, 2)
    org['y'] = round(org['y'], 2)
    org['cluster'] = clid
    org['clusterName'] = cluster['name']
    org['isNew'] = True
    cluster['orgs'].append(org)

added = 0
for clid, orgs in new_orgs.items():
    for org in orgs:
        place(clid, org)
        added += 1
print('added', added, 'new orgs')

# Update Escape's note (re-scan, not new) with Continuous AI Pentesting launch
for c in d['clusters']:
    for o in c['orgs']:
        if o['name'].lower() == 'escape':
            o['note'] = ('Offensive security engineering platform; AI agents discover/test/remediate vulns in engineering '
                         'workflows incl. API/GraphQL/LLM; YC/Balderton-backed. Nov 19, 2026 launched Continuous AI Pentesting '
                         '— tests every release in minutes for web/API/MCP, in CI/CD. $18M Series A (Balderton + IRIS), ~$22M total.')
            print('updated Escape note')

# recompute cluster counts
total = 0
for c in d['clusters']:
    c['count'] = len(c['orgs'])
    total += len(c['orgs'])
print('total orgs:', total)

# fix any duplicate exact (x,y) within a cluster
for c in d['clusters']:
    seen = set()
    for o in c['orgs']:
        key = (round(o['x'],2), round(o['y'],2))
        if key in seen:
            o['x'] = round(o['x'] + 0.41, 2)
        seen.add((round(o['x'],2), round(o['y'],2)))

# verify uniqueness
uniq_ok = True
for c in d['clusters']:
    pts = [(round(o['x'],2), round(o['y'],2)) for o in c['orgs']]
    u = len(set(pts))
    if u < len(pts):
        print(f'  !! {c["id"]} still has collisions {u}/{len(pts)}')
        uniq_ok = False
print('all unique per cluster:', uniq_ok)

json.dump(d, open(OUT, 'w'), indent=1, ensure_ascii=False)
print('wrote', OUT, 'with', total, 'orgs across', len(d['clusters']), 'clusters')
