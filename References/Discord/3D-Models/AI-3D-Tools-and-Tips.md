---
title: "AI 3D Tools and Tips"
created: 2026-11-02
type: reference
status: reference
source: "Discord · millionaires club · #3d-models"
tags:
  - reference
  - 3d-models
  - tools
  - ai-workflow
  - discord
---

# AI 3D Tools and Tips

> [!summary] TL;DR
> Tools and advice from #3d-models for getting better models out of Claude. Roblox Brain is a free Claude Code plugin that **shares tips with its maintainer by default**. Most people getting good models use a generator (Meshy, ForgeGUI) rather than raw Claude part-building.

## Tools
| Tool | What it is | Notes | Thread |
|---|---|---|---|
| **Roblox Brain** | Free Claude Code plugin with a Roblox knowledge base (UI scaling, remote security, DataStores, VFX, lighting, modeling, mobile input, monetization) that's searched automatically | Install: `/plugin marketplace add AkitoDevs/roblox-brain` then `/plugin install roblox-brain@roblox-brain` (Node 18+). MIT, https://github.com/AkitoDevs/roblox-brain. ⚠️ **Sharing is on by default:** after tasks it sends the maintainer the topic, problem, fix and API names. Say "turn off Roblox Brain sharing" to stop it. It overlaps this vault's own `System/` standards. The author calls it "early phase". | [post](https://discord.com/channels/1553505173136081030/1564003176183762985) |
| **RefForge** | Windows app that automates a Meshy pipeline: reference image → optimized, Studio-ready model | Promoted by a third party; distributed through their own Discord. Uses Meshy credits. | [post](https://discord.com/channels/1553505173136081030/1566525267172794408) |
| **skill_clothing_roblox** | Claude skill for generating R6/R15 character skins/clothing | https://github.com/Wongsakorn-krub/skill_clothing_roblox | [post](https://discord.com/channels/1553505173136081030/1566404245115244645) |
| **1-Stud Kit** | Stud-style environment builder | [[References/Discord/3D-Models/One-Stud-Kit]] | [post](https://discord.com/channels/1553505173136081030/1556753336735113246) |

## Tips from threads
- **Score before returning:** give Claude a rubric to grade its own model against before it shows you the result ("Training Claude" thread; the author's notes are in a Claude artifact: https://claude.ai/artifact/56UGQM7uPtCywBGLwaYtsZ).
- **Generators beat part-building:** in "Claude makes bad models" (someone tried 3 days of 30-step prompts for Steal-an-Egg animals), replies point to model generators like ForgeGUI instead of having Claude assemble parts.
- **Connect Blender** as well as Studio for better models ("started teaching it texture/models").
- **Move away from ultra-low-poly stud style** for props if you're after a higher-quality simulator look (bhez, building a one-shot low-poly props skill).
- **`.glb` import:** Codex/Claude can't import `.glb` into Studio unless it controls your computer. Otherwise import manually (3D Importer).
