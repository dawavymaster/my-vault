> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-bug-fixing
---
# Extras - Bug Fixing

Added on top of the Drive notes in [[skill_bug_fixing]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** a quick triage order. (1) Read the Output error and its line. (2) Is it the server or the client? Check the script type and RunContext. (3) Add `print` or breakpoints. (4) Check timing: does the object exist yet? Use `WaitForChild` on the client.
- **Gap filled:** "Infinite yield possible" means a `WaitForChild` name is wrong or the object is never replicated, for example if it's in ServerStorage.
- **Tip:** wrap risky calls (DataStore, HTTP, Marketplace) in `pcall` and *log* the error. Don't swallow it.

## Original Luau example
```lua
local ok, err = pcall(function()
	return store:GetAsync(key)
end)
if not ok then
	warn(("[Data] load failed for %s: %s"):format(key, tostring(err)))
end
```

## Links
Drive hub: [[skill_bug_fixing]] · Second Brain: Skill - Bug Fixing and Debugging · Second Brain Home · Index: [[Drive Import Home]]
