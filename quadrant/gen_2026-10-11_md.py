#!/usr/bin/env python3
"""Generate the 2026-10-11 weekly quadrant markdown from the data JSON."""
import json, os

BASE = os.path.expanduser("~/ai-cyber-horizon/reports")
d = json.load(open(os.path.join(BASE, "2026-10-11-quadrant-data.json"), encoding="utf-8"))
m = d["meta"]
L = []

def w(s=""):
    L.append(s)

w("# 🧭 AI-Native Cyber Horizon — Weekly Quadrant")
w()
w(f"**{m['date']}** · {m['orgCount']} organisations tracked · {m['clusterCount']} clusters · {m['newCount']} new this cycle (grew from {m['movements']['grewFrom']})")
w()
w("---")
w()

# ---------------- Executive summary ----------------
w("## Executive summary")
w()
for e in m["execSummary"]:
    w(f"**{e['headline']}**")
    w()
    w(e["body"])
    w()
    w(f"> **Action (_{e['tag']}_):** {e['action']}")
    w()

# ---------------- Top recommendations ----------------
w("## Top briefing recommendations this week")
w()
for r in m["topRecommendations"]:
    w(f"### {r['name']} — {r['role']}")
    w()
    w(f"- **Do:** {r['action']}  ·  **Owning team:** {r['domain']}  ·  **Priority:** {r['priority']}")
    w(f"- **Why:** {r['body']}")
    w(f"- **One question to ask:** {r['question']}")
    w()

# ---------------- Cluster analysis ----------------
w("## Cluster-by-cluster analysis")
w()
for c in d["clusters"]:
    w(f"### {c['id']} · {c['name']} ({c['count']} orgs)")
    w()
    w(f"**Comparison & read:** {c['summary']}")
    w()
    w(f"**Recommendation:** {c['recommendation']}")
    w()
    leaders = [o for o in c["orgs"] if o["tier"] == "leader"]
    if leaders:
        w("**Cluster leaders:** " + "; ".join(f"{o['name']} ({o['hq']})" for o in leaders[:4]))
        w()
    news = [o for o in c["orgs"] if o["isNew"]]
    if news:
        w("**New this cycle:** " + "; ".join(f"{o['name']} ▲ ({o['hq']})" for o in news))
        w()

# ---------------- Movements ----------------
mv = m["movements"]
w("## Movements since last report")
w()
w(f"- **Net change:** {mv['grewFrom']} → {mv['grewTo']} (+{mv['newCount']})")
w(f"- **Context:** {mv['context']}")
w()
w("**▲ New organisations (17):**")
w()
GROUP = {}
for c in d["clusters"]:
    for o in c["orgs"]:
        if o["isNew"]:
            GROUP.setdefault(c["name"], []).append(f"{o['name']} — {o['hq']}")
for cname, orgs in GROUP.items():
    for o in orgs:
        w(f"- {o}")
w()
w("**Funding / tier changes:**")
w()
for t in mv["tierHighlights"]:
    w(f"- {t}")
w()
w("**Acquisitions:**")
w()
w(f"- {mv['acquisition']}")
w()
w(f"**T3 flags (weak signal — treat with caution):**")
w()
for t in mv["t3Flags"]:
    w(f"- {t}")
w()

# ---------------- Geography ----------------
w("## Geography snapshot")
w()
w(m["geo"])
w()

# ---------------- Appendix: where they are ----------------
w("## Appendix — every organisation with HQ city")
w()
for c in d["clusters"]:
    w(f"### {c['id']} · {c['name']} ({c['count']})")
    w()
    for o in c["orgs"]:
        flag = " ▲" if o["isNew"] else ""
        w(f"- {o['name']} — {o['hq']} — {o['tier']} / {o['signal']}{flag}")
    w()

md = "\n".join(L) + "\n"
out = os.path.join(BASE, "2026-10-11-quadrant.md")
open(out, "w", encoding="utf-8").write(md)
print("WROTE", out, f"({len(md)} chars, {len(L)} lines)")