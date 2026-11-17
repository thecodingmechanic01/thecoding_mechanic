"""Daily job: render the next episode, run QA, and put a post package in output/ep<id>/.

  python pipeline/run_daily.py          # next unrendered episode
  python pipeline/run_daily.py --id 16  # specific episode

On success, writes output/ep<id>/READY_TO_POST.md. Posting is a separate, human-approved step
(see docs/WORKFLOW.md, step 6). This script never posts anything.
"""
import datetime, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render, qa, lint_content  # noqa: E402

LOG = os.path.join(render.ROOT, "output", "daily.log")


def log(msg):
    line = f"{datetime.datetime.now():%Y-%m-%d %H:%M} {msg}"
    print(line)
    with open(LOG, "a", encoding="utf-8") as fh: fh.write(line + "\n")


def main():
    eps = render.load_topics()
    if "--id" in sys.argv:
        ep = next(e for e in eps if e["id"] == int(sys.argv[sys.argv.index("--id") + 1]))
    else:
        ep = render.next_episode(eps)
    if not ep:
        log("NO EPISODES LEFT: add more to content/topics.json"); return 2
    if not lint_content.lint(ep):
        log(f"CONTENT CHECK FAILED ep{ep['id']}: see output/ep{ep['id']}/content_report.txt"); return 1
    log(f"render ep{ep['id']} {ep['slug']}")
    render.render(ep)
    if not qa.run(ep["id"]):
        log(f"QA FAILED ep{ep['id']}"); return 1
    d = render.ep_dir(ep["id"])
    with open(os.path.join(d, "READY_TO_POST.md"), "w", encoding="utf-8") as fh:
        fh.write(f"# EP {ep['id']}: {ep['title']}\n\nVideo: ep{ep['id']}.mp4\n\n## Caption\n\n{ep['caption']}\n")
    log(f"READY ep{ep['id']} -> {d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
