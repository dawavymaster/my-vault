---
title: "Claude prompt pack for tool use"
tags: [tools, prompts, prompt-pack, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Claude prompt pack for tool use

## Purpose
Copy-ready prompts for the owner or a coordinator to hand Claude (or a helper agent) for tool-heavy SMASH jobs. Each prompt builds in this track's safety rules and verification loops, so the helper can't skip them without saying so.

## How to use
Paste the block and fill in the angle-bracket fields. Every prompt ends with a required **receipt** in the [67 format](67%20Evidence%20receipt%20format%20for%20tool%20work.md).

### P1. Read-only Studio investigation
```text
Read SmashBrain INDEX, Rules/INDEX, Owner preferences, then P Tools Automation Recipes notes 01-04.
Task: find <what> in the live Smash Universe place. READ-ONLY: no writes, no Play, no require() of game modules.
Use the official Roblox_Studio MCP: list_roblox_studios -> pick place 123183928199368 -> get_studio_state -> probes.
Return: findings with script paths + line excerpts (≤ 300 chars each), anything uncertain marked "unverified",
and a receipt (route used, studio_id, play state, calls made).
```

### P2. Multi-script change through an installer
```text
Follow P notes 17-20 exactly. Build install_<tag>.luau + rollback_<tag>.luau from a fresh snapshot
(note 24 or the :8195 receiver). Generator: Python build script with anchor counts checked (note 18), selene (25),
limits audit on the patched sources (30). Do NOT run it in Studio. Deliver: both files, the dry-run instructions for the owner
(Edit mode, command bar, DRY_RUN=true first), expected report lines, and which loops (64) remain for after apply.
```

### P3. Runtime check of an ability
```text
Owner has approved a playtest now. Follow note 07. Hero <name>, ability <X/C/V/G>.
Expected: <state delta, e.g. dummy HP -12, cooldown attribute set 6s>. Respect G-only control denial.
Bracket the window with log markers (note 13). Stop Play at the end and confirm Edit state.
Report the observed values vs expected, errors between markers, and say clearly that visuals/feel were NOT verified.
```

### P4. Skin texture pass (Figma)
```text
Load skill figma-use. Follow notes 51, 52, 54. Templates are 585x559; shapes only, no text; Theme rules from Owner preferences;
reference images: <paths> (open and look at them first, list what you observed).
After the write: export PNG at scale 1, decode, run the validator (note 56) with allow-list <panels>,
seam report on the torso ring, then a comparison sheet next to the reference (note 57).
Do not upload. Return node ids, file paths, validator output, and the sheet for owner review.
```

### P5. Blender build plus export
```text
Headless only (note 43 launcher with E-core affinity). Print bpy.app.version first and stop if not 4.4.x (note 50).
Build via the Skins327 kit pattern (note 44), export FBX with the explicit settings in note 45, run check_import.py,
render front/threequarter/back/side/target + 3 ortho (note 47), build the side-by-side with the reference.
Never model hair. Return manifest summary (pieces, tris), IMPORT CHECK line, sheet paths; state what still needs Studio checks (L13).
```

### P6. Open Cloud task (test universe only)
```text
Key is in env ROBLOX_OC_KEY (never print it). Universe/place are TEST ids <u>/<p>; refuse if place == 123183928199368.
Use the oc.py client (note 38). Introspect the key first and record scope names only.
Run: <Luau Execution script | asset upload | datastore read>. Poll through QUEUED. Return outputs, logs (trimmed), and receipt.
```

### P7. Visual regression around a change
```text
Before changing anything, define 3 target shots + 1 control shot (camera/look-at coordinates) per note 10.
Capture BEFORE, apply change, capture AFTER with identical ids/coordinates. Run change gate (59) — targets must change,
control must not — and build comparison sheets (57). Look at the sheets yourself at zoom and describe what changed.
Do not call it "good"; present the sheets for the owner.
```

### P8. Tool proposal
```text
Before proposing any new plugin/MCP/extension, read P notes 60-61 and C "What we should NOT add".
Answer: what gap no connected tool covers; pinned version; install method (no remote-script installers without owner review);
licence/cost; destination witness (one small artifact test). If any answer is missing, don't propose it.
```

## Universal footer (append to any tool prompt)
```text
Rules: vault first; never save/publish the place; never handle credentials; never kill processes; ZZ-name temporary objects
and delete them; record every change in the vault (hero/map/system note + 99 Vault Administration/History/Timeline.md). End with a receipt:
route, ids, calls, artifacts (paths), loops run (note 64 numbers), loops skipped and why, remaining defects.
```

## Failure checklist
- The footer was dropped.
- A prompt that lets a helper "test in Play" without owner approval.
- Prompts asking for "make it look good" with no reference paths.
- Prompts that allow production ids.

## Sources
- This track's notes.
- [F master prompt pack](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/INDEX.md) for the general prompt structure. The vault CLAUDE.md rules are embedded in the prompts.

## Evidence limits
None of these prompts has been tried on a helper in this research session.

## Next exercise
Use P1 on a real question (for example "where is the TAB scoreboard built?"). Compare the receipt with the 67 format, and tighten the prompt where the helper strayed.

Related: [Track P index](INDEX.md) · [64 verification loops](64%20Verification%20loop%20library.md) · [67 receipts](67%20Evidence%20receipt%20format%20for%20tool%20work.md) · [Tool handoff 2026-10-24](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Claude%20handoff%20for%20tool%20use.md)
