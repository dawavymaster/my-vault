---
title: "Claude Animation Workflow"
created: 2026-11-02
type: reference
status: reference
source: "Discord · millionaires club · #animations"
tags:
  - reference
  - animation
  - ai-workflow
  - blender
  - discord
---

# Claude Animation Workflow

> [!summary] TL;DR
> The best Claude animations in #animations were made **in Blender through the Blender MCP on an IK rig**, not in Studio. Give Claude reference videos and iterate; even vague prompts ("make me a fist M1 combo") work once the setup is right. A free R6 IK rig `.blend` is in `attachments/`.

## Setup that works
- **Blender MCP, not Studio:** have Claude animate in Blender, create a **new workspace** for each animation and work in **Pose Mode** on an IK rig. Studio animation plugins are only for your own tweaks and for importing Blender animations ([thread](https://discord.com/channels/1553505173136081030/1556257625589678122)).
- **Teach the fundamentals:** "teach your Claude how to animate on an IK rig and how animation actually works" (same thread).
- **References and detail:** "claude is bad at animation, but … if you are very detailed with your prompts and give it enough references it will have no choice but to do a good job" ([animation training tool](https://discord.com/channels/1553505173136081030/1566375031485890691)).
- **Easing:** if a walk looks choppy, ask for sine in/out easing ([thread](https://discord.com/channels/1553505173136081030/1559768654214602803)).
- **Legs** are the most common weak spot in Claude M1 combos ([r6 animation skill](https://discord.com/channels/1553505173136081030/1557851274349650022)).

## Example prompts (Mythic, JJS-style one-piece game, Blender)
[Thread](https://discord.com/channels/1553505173136081030/1558641724304261130). Each prompt came with reference videos attached:

```text
I want you to build me a run cycle for the game so its not just the r6 walking animation.
Make the run cycle using the references I've given you in blender. Make it high quality please.
```
```text
Work on the walk animation for the back, and side to side movements. Attached is another
reference video. The walk/side to side/back walking anim will be more similar to the base
r6 walking animation. Just a simple walk. Get to work on blender.
```
Iterate after that ("tweak it with more references"). Then add dash, jump and M1s.

## Showcases (all Claude-made, for quality bar)
- [Xyzin R6 animation skill](https://discord.com/channels/1553505173136081030/1556127176116535326): every animation made from vague prompts
- [azta r6 animation skill](https://discord.com/channels/1553505173136081030/1557851274349650022): short prompts such as "create me a sprint animation"
- [koji's AI animation prog](https://discord.com/channels/1553505173136081030/1565606905160667167)

## Attachments
- `attachments/r6-ik-rig.blend` (3.4 MB): R6 rig with a bone structure, for use with the Blender MCP. Scanned 2026-11-02: no embedded Python or text scripts.

## Deliberately not saved
- **"FREE MOON ANIMATOR"** (`moony_v36000byRubiDM.rbxmx`): an unofficial copy of the paid Moon Animator 2 plugin. Even in the thread, assistants refused to use it as "not the real one". Buy it, or use the [Eclipse Animator](https://create.roblox.com/store/asset/86116556258301/Eclipse-Animator) from [[References/Discord/VFX/VFX-Tools-and-Plugins]].
