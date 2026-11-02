---
title: "Local file server bridge recipe"
tags: [tools, studio, http, python, bridge, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Local file server bridge recipe

## Purpose
Studio can't read the PC's files directly. The project's bridge is a set of tiny local web servers. Studio's HttpService fetches files from 127.0.0.1 (ports 8193 and 8194), and a receiver on 8195 accepts POSTed script sources so Claude can diff them. This note is the minimal, safe, standard-library way to run both directions.

## Mechanism
- With **Allow HTTP Requests** on (Game Settings > Security), Studio can call `HttpService:GetAsync` and `PostAsync`. Turning it on is an owner action.
- A local server bound to **127.0.0.1** is reachable only from this PC.
- Studio-side code runs from the command bar or MCP `execute_luau` (Edit). The patch-set applier fetches `patchset.json` from :8194 this way.

## Recipe A: serve files to Studio (read-only)
```powershell
# from the folder to expose; bind to loopback only
python -I -m http.server 8194 --bind 127.0.0.1 --directory "C:\Users\hayks\OneDrive\Documents\RobloxGames"
```
Studio side:
```lua
local HttpService = game:GetService("HttpService")
local ok, body = pcall(HttpService.GetAsync, HttpService, "http://127.0.0.1:8194/Blender/_audit/gameplay/patchset.json", true)
if not ok then error("is the :8194 server running? " .. tostring(body)) end
local data = HttpService:JSONDecode(body)
return #data
```
The second argument `true` disables caching, so a re-run gets fresh bytes.

## Recipe B: receive sources from Studio (write to disk)
```python
# receiver.py: python -I receiver.py 8195 C:\work\live_src
import http.server, json, pathlib, sys, re
PORT, OUT = int(sys.argv[1]), pathlib.Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
SAFE = re.compile(r"[^A-Za-z0-9_.-]")
class H(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        if n > 2_500_000: self.send_error(413); return
        items = json.loads(self.rfile.read(n))
        for it in items:
            name = SAFE.sub("_", it["name"])[:180] + ".luau"
            (OUT / name).write_text(it["source"], encoding="utf-8", newline="")
        self.send_response(200); self.end_headers(); self.wfile.write(b"ok")
    def log_message(self, *a): pass
http.server.HTTPServer(("127.0.0.1", PORT), H).serve_forever()
```
Studio side, in batches under about 2 MB (vault limit):
```lua
local HttpService = game:GetService("HttpService")
local batch, size = {}, 0
local function flush()
    if #batch == 0 then return end
    HttpService:PostAsync("http://127.0.0.1:8195/", HttpService:JSONEncode(batch))
    batch, size = {}, 0
end
for _, s in game:GetService("ServerScriptService"):GetDescendants() do
    if s:IsA("LuaSourceContainer") then
        table.insert(batch, { name = s:GetFullName(), source = s.Source })
        size += #s.Source
        if size > 1_500_000 then flush(); task.wait() end
    end
end
flush()
```
`newline=""` keeps CRLF exactly as Studio had it, which matters for anchors ([19](19%20Anchor%20design%20for%20source%20patches.md)). The filename sanitiser stops path traversal (`..\`) from a crafted name.

## Applying it to SMASH
- The port table lives in [Local file servers](../../Production%20Guides/Local%20file%20servers.md). Keep using the same ports so the existing installers keep working.
- An alternative for full snapshots is to have the owner save a copy `.rbxl` and run [rojo syncback](24%20Rojo%20syncback%20-%20pull%20a%20saved%20place%20into%20files%20for%20diffing.md) on it. That needs no HTTP and no running server.
- **Stop the servers at the end of the session.** Use the task's own stop, not a blanket process kill: the track rules forbid killing processes the owner didn't ask about.

## Failure checklist
- Binding to `0.0.0.0`, which exposes the folder to the network.
- Serving a folder containing secrets (API keys). Serve the narrowest folder possible.
- POST batches over 2 MB fail.
- HTTP disabled in Game Settings: the error looks like a network failure.
- Turning HttpService on in the live game's settings and forgetting it. That is a published-game setting the owner should decide.
- No size cap on the receiver.

## Sources
- [Local file servers](../../Production%20Guides/Local%20file%20servers.md) (vault): ports and the 2 MB batch limit.
- `apply_patchset.luau` (local): `GetAsync(URL, true)` with an error hint.
- Python `http.server` standard library (general knowledge; the `--bind` and `--directory` flags exist in Python 3.7+).

## Evidence limits
**The receiver was tested on 2026-10-25** in the scratch lab on port 18195, under a 12 s `timeout` so it stopped by itself:
- a valid POST wrote `ServerScriptService.Main.luau` with its CRLF preserved (checked with `od`);
- a traversal name `..\..\evil` was saved inside the folder as `.._.._evil.luau`, so it never escaped;
- a 3 MB body returned 413.

The Studio-side snippets haven't been run in this session. The served direction (:8194) is already in use in this project.

## Next exercise
From Studio, in a scratch place, POST one ModuleScript's source to the receiver and diff it against the source read through MCP `script_read`.

Related: [Track P index](INDEX.md) · [Local file servers](../../Production%20Guides/Local%20file%20servers.md) · [24 syncback](24%20Rojo%20syncback%20-%20pull%20a%20saved%20place%20into%20files%20for%20diffing.md) · [17 installer](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md)
