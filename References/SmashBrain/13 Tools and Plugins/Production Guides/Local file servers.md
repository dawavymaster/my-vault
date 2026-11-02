---
title: Local file servers
tags: [workflow, studio, servers]
date: 2026-10-10
---
# Local file servers

Studio cannot read files on the PC directly, so Claude runs tiny local web servers that only the owner's machine can reach. Studio's HttpService (Allow HTTP Requests must be on) talks to them on 127.0.0.1.

| Port | Direction | What |
|---|---|---|
| 8193 | PC to Studio | Serves `Blender\Metro186` (e.g. `import/truth.json`, `import/hoj/integrate.lua`, `Cine189/`). This is how Studio reads Lua, data and truth files. |
| 8194 | PC to Studio | Serves the wider Blender folder (cutscene code, hologram data, Hall data). |
| 8195 | Studio to PC | A receiver: Studio POSTs JSON batches of `{name, source}` and the server writes them to disk, so Claude can read and diff live scripts. |
| 8190–8192 | PC to Studio | Older servers used for earlier jobs (e.g. Prime184 `lua/`). |

- Servers run until Claude stops them or the session ends. If an import or fetch fails, check the server is still running and restart it.
- Keep POST batches under about 2 MB.

Related: [Importing into Studio](Importing%20into%20Studio.md), [Helper agents](../../14%20Studio%20Production/Workflows/Helper%20agents.md), [Workflows](../../14%20Studio%20Production/Workflows/INDEX.md)
