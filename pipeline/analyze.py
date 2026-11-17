"""Daily performance review: turns analytics/posts.csv into a report and concrete changes.

  python pipeline/analyze.py
Reads every snapshot in analytics/posts.csv (one row per post per day, collected by Claude in Chrome:
see docs/WORKFLOW.md "Daily review"), compares the latest snapshot with the previous one, and writes
analytics/reports/<date>.md. The "Next episode changes" section is the to-do list for content/topics.json.
"""
import csv, os, statistics as st, sys
sys.stdout.reconfigure(encoding="utf-8")
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(ROOT, "analytics", "posts.csv")
NUM = ["views", "viewers", "follower_view_pct", "avg_watch_s", "likes", "comments", "saves", "shares", "profile_visits", "follows"]


def load():
    snaps = defaultdict(dict)
    with open(CSV, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            for k in NUM: r[k] = float(r[k] or 0)
            snaps[r["snapshot_date"]][r["shortcode"]] = r
    return dict(sorted(snaps.items()))


def rates(r):
    v = max(r["views"], 1)
    return {"eng%": 100 * (r["likes"] + r["comments"] + r["saves"] + r["shares"]) / v,
            "saves+shares/1k": 1000 * (r["saves"] + r["shares"]) / v,
            "comments/1k": 1000 * r["comments"] / v,
            "follows/1k": 1000 * r["follows"] / v,
            "watch_s": r["avg_watch_s"]}


def main():
    snaps = load(); dates = list(snaps); today = dates[-1]; cur = snaps[today]
    prev = snaps[dates[-2]] if len(dates) > 1 else {}
    rows = sorted(cur.values(), key=lambda r: -r["views"])
    tot = {k: sum(r[k] for r in rows) for k in NUM}
    R = rates(tot | {"avg_watch_s": st.mean(r["avg_watch_s"] for r in rows)})
    med_views = st.median(r["views"] for r in rows)
    out = [f"# Daily review {today}", "",
           f"**{len(rows)} posts · {int(tot['views'])} views · {int(tot['follows'])} follows from reels**", "",
           "| Account metric | Value | Target |", "|---|---|---|",
           f"| Avg watch time | {R['watch_s']:.1f} s | ≥ 8 s |",
           f"| Engagement (likes+comments+saves+shares / views) | {R['eng%']:.1f}% | ≥ 5% |",
           f"| Saves+shares per 1k views | {R['saves+shares/1k']:.1f} | ≥ 15 |",
           f"| Comments per 1k views | {R['comments/1k']:.1f} | ≥ 5 |",
           f"| **Follows per 1k views** | **{R['follows/1k']:.1f}** | ≥ 10 |", "",
           "## Posts (sorted by views; ★ = beat the median by 1.3×)", "",
           "| Post | Format | Views | Δ views | Watch s | Eng % | Saves+Sh | Comments | Follows |", "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        x = rates(r); d = r["views"] - prev[r["shortcode"]]["views"] if r["shortcode"] in prev else None
        star = " ★" if r["views"] >= 1.3 * med_views else ""
        out.append(f"| {r['title']}{star} | {r['format']} | {int(r['views'])} | {'' if d is None else f'{d:+.0f}'} | {r['avg_watch_s']:.0f} | "
                   f"{x['eng%']:.1f} | {int(r['saves'] + r['shares'])} | {int(r['comments'])} | {int(r['follows'])} |")

    # by format: compares old text-only reels with the new voiced format once both exist
    fm = defaultdict(list)
    for r in rows: fm[r["format"]].append(r)
    if len(fm) > 1:
        out += ["", "## Format comparison", "", "| Format | Posts | Median views | Avg watch s | Follows/1k |", "|---|---|---|---|---|"]
        for f, rs in fm.items():
            t = {k: sum(r[k] for r in rs) for k in NUM}
            out.append(f"| {f} | {len(rs)} | {st.median(r['views'] for r in rs):.0f} | {st.mean(r['avg_watch_s'] for r in rs):.1f} | {1000 * t['follows'] / max(t['views'], 1):.1f} |")

    # rules -> changes for the next episodes
    todo = []
    if R["watch_s"] < 5:
        todo.append("**Retention is the bottleneck** (people leave in the first seconds). Put the code-level claim AND moving "
                    "code on screen in frame 1 (no empty intro). The spoken hook must be ≤ 3 s and score ≥ 60 on hookscore. "
                    "Try the quiz *first* in the hook: \"What does `if []:` do? Most people get it wrong.\"")
    if R["comments/1k"] < 5:
        todo.append("**Comments are almost zero.** Keep the 'Your turn, mechanic' quiz, ask for the answer as a single "
                    "character in the caption (\"Comment A or B\"), and reply to every comment in the first hour (`/ig-reply`).")
    if R["saves+shares/1k"] < 15:
        todo.append("**Low saves/shares.** End every episode with a one-line rule card worth screenshotting, and say "
                    "\"save this for your next bug\" once, in the caption only.")
    if R["follows/1k"] < 10:
        todo.append("**Few follows.** Make the series obvious: 'EP 15/30' badge, tomorrow's topic in the outro (done), and "
                    "pin the 3 best reels on the profile.")
    best = max(rows, key=lambda r: rates(r)["saves+shares/1k"] + 2 * rates(r)["follows/1k"])
    todo.append(f"**Do more of:** \"{best['title']}\" (best saves/follows mix). Its pattern: a concrete A-vs-B or a rule you can apply.")
    worst = [r for r in rows if r["views"] < .5 * med_views]
    if worst:
        todo.append("**Under half the median views:** " + ", ".join(f"\"{r['title']}\"" for r in worst) +
                    ". Check whether these went out on the same days or at the same times before blaming the topic.")
    out += ["", "## Next episode changes", ""] + [f"{i + 1}. {t}" for i, t in enumerate(todo)]
    os.makedirs(os.path.join(ROOT, "analytics", "reports"), exist_ok=True)
    p = os.path.join(ROOT, "analytics", "reports", f"{today}.md")
    open(p, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out)); print("\n->", p)


if __name__ == "__main__":
    main()
