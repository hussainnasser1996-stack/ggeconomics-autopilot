"""bufferapi.py: the ONE way every script talks to Buffer (30 Nov).

Why: the GG Economics Buffer key used its whole 30-day allowance (3,000 calls; also 600/24 h, 150/15 min) by 30 Nov.
Every 429 was retried 3-5 times (each retry is billed), status reads ran on every post every run, and Buffer then
refused all calls for ~15 days, so TikTok and Instagram-via-Buffer got nothing from 24 Nov.
Now:
- a 429 with a long Retry-After writes log/buffer_block.json; until that time NO script calls Buffer at all;
- no retries on 429 (only one short wait when Retry-After <= 30 s);
- every call is counted per UTC day in log/buffer_calls.json; reads stop at READ_CAP a day so writes (bookings) keep room.
Writes are ~6 a day (IG Reel + TikTok x 3 posts). Budget: 3,000 / 30 d = 100 a day.
"""
import json, os, time, datetime, urllib.request, urllib.error
from pathlib import Path
AP = Path(__file__).resolve().parents[1]
BLOCK = AP / "log/buffer_block.json"; CALLS = AP / "log/buffer_calls.json"
READ_CAP = 40                          # reads per UTC day (monitor + analytics + duplicate checks together)

class BufferBlocked(RuntimeError): pass

def _now(): return datetime.datetime.now(datetime.timezone.utc)
def blocked_until():
    try:
        u = datetime.datetime.fromisoformat(json.loads(BLOCK.read_text())["until"])
        return u if u > _now() else None
    except Exception: return None
def _count(kind):
    d = _now().date().isoformat()
    try: c = json.loads(CALLS.read_text())
    except Exception: c = {}
    c = {k: v for k, v in c.items() if k >= (_now().date() - datetime.timedelta(days=35)).isoformat()}
    c.setdefault(d, {"read": 0, "write": 0})[kind] += 1
    CALLS.write_text(json.dumps(c, indent=1, sort_keys=True)); return c[d]
def reads_today():
    try: return json.loads(CALLS.read_text()).get(_now().date().isoformat(), {}).get("read", 0)
    except Exception: return 0

def gql(q, v, key=None, write=False, timeout=60):
    """Returns the full GraphQL body ({data, errors}). Raises BufferBlocked instead of calling when we must not."""
    u = blocked_until()
    if u: raise BufferBlocked(f"Buffer API allowance used up until {u:%d %b %H:%M} UTC: not called")
    if not write and reads_today() >= READ_CAP: raise BufferBlocked(f"daily Buffer read cap ({READ_CAP}) reached: not called")
    key = key or os.environ.get("BUFFER_API_KEY")
    if not key: raise BufferBlocked("no BUFFER_API_KEY")
    req = urllib.request.Request("https://api.buffer.com", data=json.dumps({"query": q, "variables": v}).encode(),
          headers={"Content-Type": "application/json", "Authorization": "Bearer " + key}, method="POST")
    for attempt in range(2):
        _count("write" if write else "read")
        try: return json.loads(urllib.request.urlopen(req, timeout=timeout).read())
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            ra = int(e.headers.get("Retry-After") or 0)
            if ra <= 30 and attempt == 0: time.sleep(max(ra, 5)); continue
            until = _now() + datetime.timedelta(seconds=max(ra, 900))
            BLOCK.write_text(json.dumps({"until": until.isoformat(), "set": _now().isoformat(), "retry_after_s": ra,
                                         "limits": e.headers.get_all("ratelimit") or []}, indent=1))
            raise BufferBlocked(f"Buffer 429, allowance used up until {until:%d %b %H:%M} UTC")
