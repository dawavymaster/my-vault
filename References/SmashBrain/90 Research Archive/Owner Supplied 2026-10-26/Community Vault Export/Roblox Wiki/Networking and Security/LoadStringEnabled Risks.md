> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# LoadStringEnabled Risks

`ServerScriptService.LoadStringEnabled` lets server scripts compile and run strings as code with `loadstring`. Leave it off.

- Off by default; `loadstring` never works on clients in live games.
- If on, any path where a string from a player, HTTP response, or DataStore reaches `loadstring` becomes remote code execution on your server.
- Backdoors commonly turn it on or rely on it existing. See [[Backdoors in Free Models]].
- Code built from strings also skips Luau optimizations and type checking.
- Legit needs (admin consoles, mod scripting) are better served by a whitelisted command parser.

## Links
[[Networking and Security]] · [[Backdoors in Free Models]] · [[require by Asset ID Risk]] · [[HTTP Request Security]] · [[Luau]] · [[Roblox Wiki]]
