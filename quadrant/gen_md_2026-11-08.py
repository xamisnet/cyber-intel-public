#!/usr/bin/env python3
"""Generate the weekly quadrant markdown (2026-11-08) from the data JSON."""
import json

d = json.load(open("reports/2026-11-08-quadrant-data.json"))
m = d["meta"]
clusters = d["clusters"]

L = []
L.append("# 🧭 AI-Native Cyber Horizon — Weekly Quadrant — 2026-11-08\n")
L.append(f"**{m['orgCount']} organizations tracked · {m['clusterCount']} comparable-services clusters · {m['newCount']} new this cycle**\n")
L.append(f"\nPrevious report: {m['prevDate']}. Source: {m['source']}. Signal tiers applied (T1 = independent validation/traction, T2 = credible launch/founder signal, T3 = marketing-only).\n")

# ---- Executive summary ----
L.append("\n## 1. Executive summary\n")
L.append("This week is defined by **consolidation into the big platforms**. CrowdStrike placed a ~$500M double bet on AI security — acquiring Fiddler AI (~$400M, AI-agent observability) and Dreadnode (~$95M, offensive-AI red teaming) in one move — while Palo Alto Networks entered talks to buy Clutch Security (~$500M, non-human-identity security). The message to a CISO: the most valuable AI-security primitives (agent observability, offensive-AI testing, NHI governance) are being absorbed into the endpoint/identity platforms you already run.\n")
L.append("The six themes that matter:\n")
for s in m["execSummary"]:
    L.append(f"- **{s['headline']}** — {s['body']} → *{s['action']}* `{s['tag']}`\n")
L.append("\n**What to do this week:** anchor near-term spend on the T1 leaders, brief the two/three that are about to be acquired, and treat non-human identity as an urgent program rather than a vendor question.\n")

# ---- Cluster-by-cluster ----
L.append("\n## 2. Cluster-by-cluster analysis\n")
for c in clusters:
    L.append(f"\n### {c['id']} · {c['name']} — {c['count']} orgs\n")
    L.append(f"**Comparison & interpretation:** {c['summary']}\n")
    L.append(f"**Recommendation:** {c['recommendation']}\n")

# ---- Movements ----
L.append("\n## 3. Movements since 2026-11-01\n")
L.append(f"- **New orgs:** +{m['movements']['newCount']} ({m['movements']['grewFrom']} → {m['movements']['grewTo']})\n")
L.append(f"- **Acquisitions / M&A:** {m['movements']['acquisition']}\n")
L.append("- **Tier / funding highlights:**\n")
for t in m["movements"]["tierHighlights"]:
    L.append(f"  - {t}\n")
if m["movements"]["t3Flags"]:
    L.append("- **T3 / marketing-only flags:**\n")
    for t in m["movements"]["t3Flags"]:
        L.append(f"  - {t}\n")
L.append(f"\n- **Context:** {m['movements']['context']}\n")

# ---- Top recommendations ----
L.append("\n## 4. Top briefing recommendations this week\n")
for i, r in enumerate(m["topRecommendations"], 1):
    L.append(f"**{i}. {r['name']}** — {r['role']}\n")
    L.append(f"- Action: **{r['action']}** · Owning team: {r['domain']} · Priority: {r['priority']}\n")
    L.append(f"- Why: {r['body']}\n")
    L.append(f"- Ask: \"{r['question']}\"\n")

# ---- Cluster leaders ----
L.append("\n## 5. Cluster leaders\n")
for cl in m["clusterLeaders"]:
    L.append(f"- **{cl[0]}:** {cl[1]} — *{cl[2]}*\n")

# ---- Geo ----
L.append(f"\n## 6. Geography\n{m['geo']}\n")

# ---- Appendix: Where they are ----
L.append("\n## 7. Appendix — \"Where they are\" (full org list with HQ city + tier)\n")
for c in clusters:
    L.append(f"\n### {c['id']} · {c['name']}\n")
    lines = []
    for o in sorted(c["orgs"], key=lambda x: x["tier"] not in ("leader", "established") if False else 0) or c["orgs"]:
        pass
    # stable ordering: by tier group then name
    tierrank = {"leader": 0, "established": 1, "visionary": 2, "niche": 3}
    orgs = sorted(c["orgs"], key=lambda o: (tierrank.get(o["tier"], 4), o["name"].lower()))
    for o in orgs:
        new = " ▲NEW" if o.get("isNew") else ""
        L.append(f"- **{o['name']}** — {o['hq']} — {o['tier']} ({o['signal']}){new}\n")

open("reports/2026-11-08-quadrant.md", "w").write("".join(L))
print("wrote reports/2026-11-08-quadrant.md")
print("length:", len("".join(L)))
