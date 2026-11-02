---
title: "Rate limits and long-running operation polling"
tags: [tools, open-cloud, python, polling, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Rate limits and long-running operation polling

## Purpose
This is one small, tested, standard-library Python client that every Open Cloud recipe in this track uses. It handles HTTP 429 (Too Many Requests) and 5xx errors correctly, polls long-running operations with backoff, and runs Luau Execution tasks to a terminal state.

## Mechanism (from the official docs)
- **Rate-limit headers:**
  - `x-ratelimit-limit` (can list several windows, for example `1000, 1000;w=60`);
  - `x-ratelimit-remaining`;
  - `x-ratelimit-reset` (seconds).
- **On 429,** honour `retry-after` when present. Otherwise back off exponentially. Undocumented limits exist, so always handle 429.
- **Counting:** API-key limits count across **all keys of the same owner**. In-game HttpService calls also count toward 500 requests per minute per server.
- **Long-running operations** return `{path, done, response?, metadata?}`. Poll `path` with exponential backoff (immediately, then 1 s, 2 s, 4 s and so on) until `done`.
- **Pagination:** `maxPageSize` with `nextPageToken`, then `pageToken`. An empty or missing token means the end.

## The client (tested)
```python
import json, os, time, urllib.error, urllib.request
BASE = os.environ.get("ROBLOX_OC_BASE", "https://apis.roblox.com")

def call(method, path, body=None, key=None, headers=None, tries=5):
    key = key or os.environ["ROBLOX_OC_KEY"]
    data, h = None, {"x-api-key": key}
    if body is not None:
        data = json.dumps(body).encode(); h["Content-Type"] = "application/json"
    h.update(headers or {})
    delay = 1.0
    for attempt in range(tries):
        req = urllib.request.Request(BASE + path, data=data, headers=h, method=method)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read(); return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < tries - 1:
                time.sleep(min(float(e.headers.get("retry-after") or delay), 60)); delay *= 2; continue
            raise RuntimeError(f"{method} {path} -> {e.code}: {e.read()[:500]!r}") from None

def poll(path, done, key=None, first=1.0, cap=30.0, deadline=600):
    t0, wait = time.time(), first
    while True:
        res = call("GET", path, key=key)
        if done(res): return res
        if time.time() - t0 > deadline: raise TimeoutError(path)
        time.sleep(wait); wait = min(wait * 2, cap)

def luau_task(universe, place, script, key=None, version=None):
    p = f"/cloud/v2/universes/{universe}/places/{place}/" + (f"versions/{version}/" if version else "") + "luau-execution-session-tasks"
    task = call("POST", p, {"script": script}, key=key)
    task = poll("/cloud/v2/" + task["path"], lambda t: t.get("state") in ("COMPLETE", "FAILED", "CANCELLED"), key=key)
    return task, call("GET", "/cloud/v2/" + task["path"] + "/logs", key=key)

def pages(path, item_key, key=None, size=100):
    token = ""
    while True:
        sep = "&" if "?" in path else "?"
        res = call("GET", f"{path}{sep}maxPageSize={size}" + (f"&pageToken={token}" if token else ""), key=key)
        yield from res.get(item_key, [])
        token = res.get("nextPageToken") or ""
        if not token: return
```
**Self-check result (2026-10-25):** `python -I oc.py` ran against a local mock server with no network and no key. It passed three things:
- the first POST got 429 with `retry-after: 0` and was retried;
- polling went through QUEUED, then PROCESSING, then COMPLETE (3 GETs);
- the logs were parsed.

The full file, with the mock self-check, is saved at `RobloxGames/Tools/Automation/oc.py`; `pages()` lives only in this note. `pages()` was then tested separately, copied straight from this note, against a 3-page mock: it returned all 6 items in order and stopped at an empty token.

## Applying it to SMASH
- **Every Open Cloud note** ([33](33%20Open%20Cloud%20Luau%20Execution%20recipe.md), [35](35%20Assets%20API%20upload%20recipe.md), [36](36%20DataStores%20v2%20read-first%20recipe.md)) imports this. Don't write ad-hoc request loops.
- **The key only ever comes from the environment.** Errors print the status and the first 500 bytes of the body, never the request headers.
- **When adopting it,** copy it into a tools folder with the mock self-check, so a change that breaks retry or polling fails locally.

## Failure checklist
- Retrying 4xx errors other than 429. Those are your bug: fix the request.
- No cap on `retry-after`.
- A polling loop with no deadline.
- Treating QUEUED as terminal.
- Printing headers in error messages, which leaks the key.
- Parallel jobs from one owner each assuming they have the full limit.

## Sources
- [Rate limits](https://create.roblox.com/docs/cloud/reference/rate-limits) and [Patterns](https://create.roblox.com/docs/cloud/reference/patterns): raw read 2026-10-25.
- [Errors reference](https://create.roblox.com/docs/cloud/reference/errors): downloaded, skimmed.
- The local mock test.

## Evidence limits
The client was tested against a mock, not against Roblox. Real error bodies and header casing may differ. urllib header lookup is case-insensitive.

## Next exercise
With a test key, make one GET of `/cloud/v2/universes/{test}` and record the `x-ratelimit-*` headers to check how the limits are counted.

Related: [Track P index](INDEX.md) · [32 endpoints](32%20Open%20Cloud%20endpoint%20and%20scope%20table.md) · [33 Luau Execution](33%20Open%20Cloud%20Luau%20Execution%20recipe.md) · [31 keys](31%20Open%20Cloud%20API%20keys%20-%20scopes%20and%20hygiene.md)
