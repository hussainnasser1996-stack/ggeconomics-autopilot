#!/usr/bin/env python3
"""slot.py (30 Nov): posts Instagram Reels on time when Buffer can't (allowance used up / refused).
Runs hourly from slot.yml. The Graph API can't schedule, so a Reel that Buffer refused waits here until its slot, then goes
straight to Instagram (publish.py --rebook instagram_reel --direct, which first checks Instagram for the same caption).
A YouTube Short that failed at publish time (within 48 h) is uploaded direct too.
slot.py <queue> <job>  = manual repost of one job direct (e.g. 2026-11-23 youtube_short)."""
import json, sys, subprocess, datetime
from pathlib import Path
AP = Path(__file__).resolve().parents[1]; now = datetime.datetime.now(datetime.timezone.utc)
def pub(q, job):
    r = subprocess.run([sys.executable, str(AP / "scripts/publish.py"), q, "--rebook", job, "--direct"],
                       capture_output=True, text=True, timeout=600)
    print(q, job, "->", r.returncode, (r.stdout + r.stderr).strip()[-300:]); return r.returncode == 0
if len(sys.argv) == 3: sys.exit(0 if pub(sys.argv[1], sys.argv[2]) else 1)
WINDOW = {"instagram_reel": 24, "youtube_short": 48}; done = 0
COUNT = "--count" in sys.argv   # 30 Nov: print how many posts are due and stop (slot.yml skips setup when 0)
for q in sorted((AP / "queue").iterdir()):
    b = q / "buffer_ids.json"
    if not b.exists() or (q / "dry").exists(): continue
    try: day = datetime.date.fromisoformat(q.name[:10])
    except ValueError: continue
    if not (now.date() - datetime.timedelta(days=2) <= day <= now.date()): continue
    bj = json.loads(b.read_text())
    try: due = datetime.datetime.fromisoformat(bj["due"].replace("Z", "+00:00"))
    except Exception: continue
    for job, hours in WINDOW.items():
        if job in (bj.get("failed") or {}) and job not in (bj.get("direct") or {}) and due - datetime.timedelta(minutes=10) <= now <= due + datetime.timedelta(hours=hours):
            if COUNT: done += 1; continue
            if done >= 3: print("cap of 3 per run reached; the monitor or next slot run continues"); break
            pub(q.name, job); done += 1
print(done if COUNT else f"slot.py: {done} posted/attempted")
