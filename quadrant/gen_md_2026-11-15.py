import json
d = json.load(open('/home/csimax/ai-cyber-horizon/reports/2026-11-15-quadrant-data.json'))
m = d['meta']
L = []
w = L.append

w("# 🧭 AI-Native Cyber Horizon — Weekly Quadrant")
w("")
w(f"**{m['date']}** · {m['orgCount']} organizations tracked · {m['clusterCount']} comparable-service clusters · {m['newCount']} new this cycle")
w("")
w("")
w("## Executive summary")
w("")
for s in m['execSummary']:
    w(f"**{s['headline']}**")
    w("")
    w(s['body'])
    w("")
    w(f"→ {s['action']}  `[{s['tag']}]`")
    w("")
    w("")

w("")
w("## What the CISO should do this week")
w("")
w("The cycle's defining development is the **Goldman-Sachs-backed $80M Series B for Daylight Security**, which moves AI-native MDR from 'interesting' to 'fundable at enterprise scale'. Second is the simultaneous arrival of **two AI-native DFIR startups** (Asymmetric Security, Cydelphi) — a new sub-category is crystallizing, and it directly attacks the SOC/IR capacity shortage. Third, the **agent control-plane remains the deepest-funded frontier** ($127M across Bay, WhiteMatter and AIR Security) and is now drawing both incumbent product lines (BeyondTrust AI Agent Security) and open-source detection (Cisco Project Quarry). Finally, **the AI-agent supply chain is a named attack surface** now, with AIR Security publishing original research on 17,800+ risky add-ons.")
w("")
w("Top three connects this week:")
w("")
w("1. **Daylight Security** (SOC, High) — book the MDR briefing; interrogate their detection/containment speed claims against the Miro/LastPass references.")
w("2. **Bay** (AI governance + appsec, High) — execution-layer agent enforcement with no agent/kernel/proxy footprint; ask how it spans devices + cloud + SaaS.")
w("3. **WhiteMatter** (AI governance + platform, Med-High) — guardian-agent-per-agent architecture; ask how it scales without becoming a bottleneck.")
w("")

w("")
w("## Cluster analysis")
w("")
for c in d['clusters']:
    new_orgs = [o for o in c['orgs'] if o.get('isNew')]
    w(f"### {c['id']} — {c['name']}  ({c['count']} orgs)")
    w("")
    w(f"**Interpretation:** {c['summary']}")
    w("")
    w(f"**Recommendation:** {c['recommendation']}")
    w("")
    if new_orgs:
        w("**New this cycle:**")
        for o in new_orgs:
            w(f"- ▲ **{o['name']}** — {o['hq']} — {o['tier']} / {o['signal']} — {o['note']}")
        w("")
    w("")

w("")
w("## Movements since " + m['prevDate'])
w("")
w(f"- **{m['movements']['newCount']} new orgs** ({m['movements']['grewFrom']} → {m['movements']['grewTo']}). No new cluster; no cluster retired; no org moved clusters.")
w(f"- **Acquisitions:** {m['movements']['acquisition']}")
w("")
w("**Tier highlights:**")
for t in m['movements']['tierHighlights']:
    w(f"- {t}")
w("")
if m['movements']['t3Flags']:
    w("**T3 flags (treat cautiously):**")
    for t in m['movements']['t3Flags']:
        w(f"- {t}")
    w("")
w("")
w("**Context:** " + m['movements']['context'])
w("")

w("")
w("## Top briefing recommendations for the week")
w("")
for r in m['topRecommendations']:
    w(f"### {r['name']} — {r['role']}")
    w(f"**Action:** {r['action']} · **Owning team:** {r['domain']} · **Priority:** {r['priority']}")
    w("")
    w(r['body'])
    w("")
    w(f"**Suggested question:** {r['question']}")
    w("")

w("")
w("## Geography")
w("")
w(m['geo'])
w("")

w("")
w("## Appendix A — Where they are (org — HQ — tier)")
w("")
w(f"Total: {m['orgCount']} organizations. Tier = leader / visionary / established / niche (magic-quadrant position per cluster).")
w("")
for c in d['clusters']:
    w(f"### {c['id']} — {c['name']} ({c['count']})")
    for o in c['orgs']:
        mark = " ▲ NEW" if o.get('isNew') else ""
        w(f"- {o['name']} — {o['hq']} — {o['tier']}·{o['signal']}{mark}")
    w("")

open('/home/csimax/ai-cyber-horizon/reports/2026-11-15-quadrant.md', 'w').write("\n".join(L))
print("wrote md, lines:", len(L))