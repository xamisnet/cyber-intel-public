#!/usr/bin/env python3
"""Generate the weekly quadrant markdown report from the data JSON."""
import json

D = json.load(open("reports/2026-10-18-quadrant-data.json"))
meta = D["meta"]
clusters = D["clusters"]

CLUSTER_NAME = {c["id"]: c["name"] for c in clusters}

L = []
a = L.append

a("# 🧭 AI-Native Cyber Horizon — Weekly Quadrant")
a("")
a(f"**{meta['date']}** — {meta['orgCount']} organisations tracked across {meta['clusterCount']} clusters — **{meta['newCount']} new** this cycle ({meta['movements']['grewFrom']} → {meta['movements']['grewTo']}).")
a("")
a("> Source: `~/ai-cyber-horizon/catalogue/catalogue.csv`. Signal tiers applied (T1 = customer/analyst/benchmark; T2 = independent press/credible team/research; T3 = sponsored/PR/marketing-only — treat cautiously).")
a("")

a("## Executive summary")
a("")
for e in meta["execSummary"]:
    a(f"- **{e['headline']}**")
    a(f"  - {e['body']}")
    a(f"  - *Action:* {e['action']}")
    a("")

a("## Recommendations for the CISO")
a("")
for r in meta["topRecommendations"]:
    a(f"### {r['name']} — {r['role']}")
    a(f"- **Action:** {r['action']} · **Domain:** {r['domain']} · **Priority:** {r['priority']}")
    a(f"- {r['body']}")
    a(f"- *Suggested question:* {r['question']}")
    a("")

a("## Cluster-by-cluster analysis")
a("")
for c in clusters:
    a(f"### {c['id']}. {c['name']} ({c['count']})")
    a("")
    a(f"**Comparison / interpretation:** {c['summary']}")
    a("")
    a(f"**Recommendation:** {c['recommendation']}")
    a("")
    new_orgs = [o for o in c["orgs"] if o["isNew"]]
    if new_orgs:
        a(f"*New this cycle ({len(new_orgs)}):* " + "; ".join(f"{o['name']} ({o['hq']})" for o in new_orgs))
        a("")

a("## Movements since last report")
a("")
a(f"- **New:** {meta['movements']['newCount']} orgs ({meta['movements']['grewFrom']} → {meta['movements']['grewTo']}).")
a(f"- **Acquisitions:** {meta['movements']['acquisition']}")
a(f"- **Context:** {meta['movements']['context']}")
a("")
a("**Tier highlights:**")
for t in meta["movements"]["tierHighlights"]:
    a(f"- {t}")
a("")
a("**T3 flags (treat cautiously):**")
for t in meta["movements"]["t3Flags"]:
    a(f"- {t}")
a("")

a("## Top briefing recommendations (this week)")
a("")
for i, r in enumerate(meta["topRecommendations"], 1):
    a(f"{i}. **{r['name']}** — {r['action']} ({r['priority']}, {r['domain']}).")
a("")
for lidx, (cid, leader, alt) in enumerate(meta["clusterLeaders"]):
    a(f"- **{leader}** leads *{CLUSTER_NAME.get(cid, cid)}* (alt: {alt}).")
a("")

a("## Where they are (HQ appendix)")
a("")
for c in clusters:
    a(f"### {c['id']}. {c['name']}")
    a("")
    rows = []
    for o in sorted(c["orgs"], key=lambda x: x["name"].lower()):
        newmark = "▲ NEW" if o["isNew"] else ""
        rows.append(f"- {o['name']} — {o['hq']} — {o['tier'].title()} ({o['signal']}) {newmark}".rstrip())
    a("\n".join(rows))
    a("")

out = "\n".join(L)
open("reports/2026-10-18-quadrant.md", "w").write(out)
print("wrote markdown:", len(out), "chars")