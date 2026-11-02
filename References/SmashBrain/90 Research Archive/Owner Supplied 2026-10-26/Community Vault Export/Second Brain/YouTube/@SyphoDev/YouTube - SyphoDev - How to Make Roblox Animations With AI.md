> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to Make Roblox Animations With AI"
tags: [source/youtube, lesson/video, art-assets]
creator: "@SyphoDev"
platform: youtube
url: https://www.youtube.com/watch?v=dlx_kf6jT08
date: 2026-10-24
transcript_language: en
---

# How to Make Roblox Animations With AI

From [[@SyphoDev Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=dlx_kf6jT08) · 2026-10-24

## Summary

Claude writes each pose as numbers (time plus an angle for every joint), Blender renders the frames, and Claude checks the rendered frames before it trusts the numbers. Shows R15 and R6 animations (punch, roundhouse kick, wave, fighting stance).

## Key steps (from the captions)

1. Install Claude Code, Blender (runs in the background), an R15 rig for Blender, and Roblox Studio with Studio MCP turned on.
2. Get the creator's animation skill (his description says it is on GitHub after joining his Discord). Not checked here. See the safety note below.
3. Describe the move in one sentence. A punch is five poses: idle, anticipation, contact, follow-through, recovery.
4. Check the rendered frames, not only the numbers. The rest pose stored in the rig can override the numbers, so the arm can show hanging down while the data says it is up.
5. Choose IK (drag the hand, the elbow is solved) or FK (rotate each joint) per limb.

## Gotchas

- Numbers and frames can disagree silently. Always look at the frames.
- The creator says the skill was updated the week before. Re-download before use.

## Safety

- The skill comes from a Discord-gated download. Read every file for code before running it.
- Studio MCP lets Claude change your game. Keep it on only for projects you are watching.

## Related

- [[Skill - AI-Assisted Dev]]
- [[Art - Rigging and Animation for Roblox]]
