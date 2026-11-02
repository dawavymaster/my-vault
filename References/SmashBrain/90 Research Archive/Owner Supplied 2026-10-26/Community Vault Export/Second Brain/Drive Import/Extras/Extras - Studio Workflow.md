> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-studio-workflow
---
# Extras - Studio Workflow

Added on top of the Drive notes in [[skill_studio_workflow]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** enable "Collaborative Editing" drafts for scripts in Team Create and commit often. Collaborators don't get your script changes until you commit.
- **Gap filled:** for AI-assisted work, sync scripts to files with Rojo so tools like Claude edit real files and git keeps history. See Skill - AI-Assisted Dev and Skill - Tooling (Rojo, CI, Testing).
- **Safety:** only install plugins from creators you trust. Plugins can insert scripts into your place. Search the place for `require(` with a number after a free-model import.

## Original Luau example
```lua
-- Command bar: list scripts that require() an asset id (common backdoor sign)
for _, s in game:GetDescendants() do
	if s:IsA("LuaSourceContainer") then
		local ok, src = pcall(function() return s.Source end)
		if ok and src:find("require%s*%(%s*%d") then warn("Check:", s:GetFullName()) end
	end
end
```

## Links
Drive hub: [[skill_studio_workflow]] · Second Brain: Skill - Studio Basics · Skill - Tooling (Rojo, CI, Testing) · Skill - AI-Assisted Dev · Second Brain Home · Index: [[Drive Import Home]]
