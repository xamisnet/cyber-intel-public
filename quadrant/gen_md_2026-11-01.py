#!/usr/bin/env python3
import json
D = json.load(open("reports/2026-11-01-quadrant-data.json"))
m, cs = D["meta"], D["clusters"]
out = []
def w(s=""):
    out.append(s)

w("# 🧭 AI-Native Cyber Horizon — Weekly Quadrant — 2026-11-01")
w()
w(f"**{m['orgCount']} organizations tracked · {m['clusterCount']} comparable-services clusters · {m['newCount']} net-new this cycle (prev {m['prevDate']})**")
w()
w("Signal tiers applied: **T1** independent/customer/benchmark-validated · **T2** press/founding-team/research · **T3** sponsored/PR-only (downweighted).")
w()

w("## 1 · Executive summary")
w()
for e in m["execSummary"]:
    w(f"- **{e['headline']}** _{e['tag']}_")
    w(f"    {e['body']}")
    w(f"    → _Action:_ {e['action']}")
    w()
w("---")
w()

w("## 2 · Recommendations for the CISO")
w()
for t in m["topRecommendations"]:
    w(f"### {t['name']} — {t['action']} ({t['priority']})")
    w(f"- **Role:** {t['role']}")
    w(f"- **Domain / owning team:** {t['domain']}")
    w(f"- **Why:** {t['body']}")
    w(f"- **Question to ask:** _{t['question']}_")
    w()
w("---")
w()

w("## 3 · Cluster-by-cluster analysis")
w()
for c in cs:
    w(f"### {c['id']} · {c['name']} — {c['count']} orgs")
    w()
    w(f"**Comparison / read:** {c['summary']}")
    w()
    w(f"**Recommendation:** {c['recommendation']}")
    w()
    # leaders
    for cl in m["clusterLeaders"]:
        if cl[0].lower() in c["name"].lower() or (cl[0] == "ASPM" and c["id"] == "N"):
            pass
    # new orgs highlight
    neworgs = [o for o in c["orgs"] if o["isNew"]]
    if neworgs:
        w("**New this cycle:**")
        w()
        for o in neworgs:
            w(f"- **{o['name']}** ({o['hq']}, {o['tier']}/{o['signal']}) — {o['note']}")
        w()
    w("---")
    w()

w("## 4 · Movements since last report")
w()
mv = m["movements"]
w(f"**{mv['newCount']} net-new orgs** ({mv['grewFrom']} → {mv['grewTo']}). New cluster: {', '.join(mv['newClusters'])}.")
w()
w(f"**Acquisition:** {mv['acquisition']}")
w()
w("**Tier highlights:**")
for t in mv["tierHighlights"]:
    w(f"- {t}")
w()
w("**T3 / marketing-only flags (treat cautiously):**")
for t in mv["t3Flags"]:
    w(f"- {t}")
w()
w(f"**Context:** {mv['context']}")
w()
w(f"**Geography:** {m['geo']}")
w()
w("---")
w()

w("## 5 · Top briefing recommendations (this week)")
w()
for t in m["topRecommendations"]:
    w(f"1. **{t['name']}** — {t['action']} · {t['domain']} · {t['priority']}")
    w(f"   {t['body']}")
    w()
w("Cluster leaders:")
for cl in m["clusterLeaders"]:
    w(f"- **{cl[0]}:** {cl[1]} · {cl[2]}")
w()
w("---")
w()

w("## 6 · Appendix — Where they are (org · HQ city · tier · signal)")
w()
for c in cs:
    w(f"### {c['id']} · {c['name']}")
    w()
    for o in sorted(c["orgs"], key=lambda x: x["name"].lower()):
        new = " ▲ NEW" if o["isNew"] else ""
        w(f"- **{o['name']}{new}** — {o['hq']} — {o['tier']} / {o['signal']}")
    w()

open("reports/2026-11-01-quadrant.md", "w").write("\n".join(out))
print("Wrote reports/2026-11-01-quadrant.md:", len("\n".join(out)), "chars")