---
title: "Helper brief template for visual tasks"
tags: [research, claude-campaign, track-f, prompting, subagents, template, visual]
date: 2026-10-25
---
# Helper brief template for visual tasks

Related: [Track F index](INDEX.md) · [Subagent brief design](06%20Subagent%20brief%20design.md) · [Pre-ship visual acceptance checklist](30%20Pre-ship%20visual%20acceptance%20checklist.md) · [Reference study protocol](31%20Reference%20study%20protocol.md) · [Helper agents](../../Workflows/Helper%20agents.md) · [Studio operating contract](../../Studio%20Playbook/Studio%20operating%20contract.md)

## Purpose

A fill-in brief for any helper doing animation, VFX, modeling, skins, hair, UI, maps or cutscenes. A helper knows only what the brief says. Every gap in the brief becomes a guess, and guesses produced this session's rejections.

## Mechanism

Anthropic's multi-agent research write-up found that a short brief like "research the semiconductor shortage" made subagents duplicate work and drift. Each subagent needs an objective, an output format, guidance on tools and sources, and clear task boundaries ([multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)). The prompting guide adds that context and motivation help Claude generalise. A rule with its reason is followed better than a bare rule ([prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)). XML tags keep instructions, context and inputs from blurring together. The project's [operating contract](../../Studio%20Playbook/Studio%20operating%20contract.md) already asks for objective, mode, owned files, constraints, exact inputs, output contract and acceptance evidence. The template below puts all of these into one fixed shape and adds the visual evidence that the four failures lacked.

## Template

Copy, fill every field, and delete nothing. Write "none" if a field does not apply.

```xml
<role>
You are the SMASH {animation | VFX | modeling | UI | world | cinematography} specialist.
You own only the files listed in <owned_outputs>. You do not publish, and you do not edit the live game unless <mode> says so.
</role>

<objective>
One sentence on what the player should see or feel.
Owner's exact words (verbatim, with date): "..."
</objective>

<why>
Why this matters and what was rejected before, e.g. "The 327 shell skins were rejected as bulky; the lantern skins are the approved method."
</why>

<mode>
research | blockout | candidate | install-in-Edit (state which). Stop after this stage and report.
</mode>

<required_reading>
- SmashBrain/99 Vault Administration/Rules/Owner preferences.md (sections: ...)
- SmashBrain/14 Studio Production/Workflows/Reference-first creation and visual acceptance.md
- Hero or system note: ...
- Research track: ...
- Known gotchas: 13 Tools and Plugins/Production Guides/Importing into Studio.md (180 degree per-mesh yaw), ...
</required_reading>

<references>
For each reference: path or URL, excerpt or time range, and what to take from it.
- Clip: C:/.../file.mp4, 5.38-7.40 s. Wide sheets: ... Beat sheet: ... (from the Reference study protocol)
- Approved in-game example to match: YellowBatman099 (Play capture path ...)
- Owner image: 91 Shared References/Reference Collections/owner-screenshots/....png
- Anti-reference (what NOT to do): ...
You must open these yourself. A summary is not a substitute for viewing.
</references>

<constraints>
Hard rules with their reasons, e.g.
- Non-mesh VFX only (ParticleEmitters, Beams, Trails, flipbooks); Green Lantern constructs excepted. Reason: owner rule 2026-10-16.
- Blocky slim R6 body; no limb or torso shells. Reason: owner rule 2026-10-25.
- Real catalog hair only, best match. Reason: owner rule 2026-10-24/25.
- No AI-look UI borders; keep Theme089/Inked Steel.
- Preserve approved locomotion (BZ1 Movement Pack 322) and G-only control-denial rules.
- No text, links or hashtags in textures (moderation).
</constraints>

<owned_outputs>
Exact folders and files you may write, e.g. Blender/Skins328/**, and nothing else.
</owned_outputs>

<acceptance>
The work is accepted only with:
1. A side-by-side image: candidate | reference | approved example, same camera.
2. Views: front, 3/4 left, 3/4 right, side, gameplay distance.
3. For imports: an asymmetric witness capture from the front in Studio.
4. For motion: an exported clip or GIF at normal speed, plus the frame ranges of known failure intervals.
5. The Pre-ship visual acceptance checklist, filled in, with a file path for each tick.
</acceptance>

<report_format>
- What I built (paths)
- Evidence (image or clip paths, what each shows)
- Checklist results (pass, fail or not run, per item)
- Stages checked (source, export, Studio Edit, Play) and stages not checked
- Known defects and open questions for the owner
Keep it under 300 words and link to the files.
</report_format>

<effort>
Expected scale: e.g. one asset, 2-3 iterations. Do not spawn further helpers.
If a reference is ambiguous, stop and return one specific question with an image rather than guessing.
</effort>
```

## Application to SMASH

- The coordinator fills this in for every visual helper. The reviewer helper gets the same `<objective>`, `<references>` and `<acceptance>`, but not the builder's beat sheet or reasoning, so its read stays independent ([Red-team and independent review](29%20Red-team%20and%20independent%20review.md)).
- `<why>` carries the history: the rejection or approved example that explains the rule. This is the cheapest way to stop a repeat.
- Keep the brief under about one screen. Link to long material instead of pasting it.

## Failure checklist

- [ ] The owner's exact words are missing or paraphrased.
- [ ] There is no approved example or anti-reference.
- [ ] The references are summaries with no paths.
- [ ] Acceptance says "looks good" instead of naming the images required.
- [ ] Two helpers own the same files.
- [ ] Mode is unclear, so a helper installs into the live place during a research step.

## Sources

- [official] Anthropic, "How we built our multi-agent research system", https://www.anthropic.com/engineering/multi-agent-research-system. Read via a fetched summary (brief contents, effort scaling, failure modes).
- [official] Prompting best practices (be clear and direct, add context, XML tags, subagent orchestration), https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read.
- [vault] Studio operating contract (helper fields). Read in full. Helper agents workflow (headings).

## Evidence limits

The template has not been A/B tested against older briefs. Its value is argued from the failure cases and the Anthropic guidance, not measured.

## Next exercise

Use it for the next two visual helpers. Count how many questions or returns each helper needs, and whether the first candidate passes the pre-ship checklist. Compare with the 327 skin and Spider325X rounds.
