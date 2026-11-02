---
title: "Evidence receipt format for tool work"
tags: [tools, evidence, receipts, template, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Evidence receipt format for tool work

## Purpose
A short, fixed-shape record attached to every tool-driven change or test. The owner and later sessions can then see what was actually done and checked, and what was **not**, without reading a transcript. It puts the vault's rule into practice: every result states its artifacts, checks and remaining defects.

## Format (markdown block, pasted into the hero, map or system note or the History entry)
```text
RECEIPT <date> <task tag>
Scope:        <one line: what was asked>
Route:        <official Roblox_Studio | community | plugin | headless Blender | Figma MCP | Open Cloud>; studio_id/place/universe
Versions:     Studio <if known>, Blender <bpy.app.version_string>, rojo/selene/stylua <versions>, plugin <name@version>
Preconditions:play state <Edit/Play>, recording stuck <yes/no>, pre-existing errors <n or summary>
Actions:      <numbered list of calls/scripts with their artifact paths>
Changed:      <scripts/instances/assets changed; backup names; installer tag; asset ids from ledger>
Loops run:    <L-numbers from note 64 with pass/fail and the number/observation>
Loops skipped:<L-numbers and why (e.g. L19 needs owner playtest)>
Artifacts:    <paths: sheets, captures, logs, reports>
Remaining:    <known defects / unverified items> -> added to 99 Vault Administration/History/Open issues.md: <yes/no>
Not done:     <explicitly: not saved, not published, no installs, no credentials handled>
```

## Rules
1. **Paths, not prose.** Every claim points to a file: a capture, a report, a log slice.
2. **Numbers where the loop produces them:** mean diff, hash bits, anchor counts, triangle counts, task state.
3. **Unverified means unverified.** Write "visual quality: not assessed" rather than leaving it out.
4. **No secrets.** Record key scope names, never keys. Don't include personal data from DataStores.
5. **One receipt per logical change.** Link it from `99 Vault Administration/History/Timeline.md`.

## Example (from this research session)
```text
RECEIPT 2026-10-25 P-selene-baseline
Scope:        lint baseline of live-code snapshot
Route:        local CLI (no Studio)
Versions:     selene 0.32.0
Preconditions:snapshot Blender/_audit/src dated 2026-10-24 (1167 files)
Actions:      1. selene.toml std="roblox"  2. selene --display-style=quiet <snapshot>
Changed:      nothing
Loops run:    L5: 60 errors / 117,704 warnings / 0 parse errors; undefined_variable 8 (SpiderCombat `wall` likely real bug)
Loops skipped:L2/L3 (no change made)
Artifacts:    scratchpad/lab/selbase/out.txt (session-temporary)
Remaining:    verify undefined-variable findings on live source -> Open issues: yes
Not done:     no Studio access, no edits, no installs
```

## Applying it to SMASH
Receipts go at the end of each work section in hero, map and system notes. They complement `99 Vault Administration/History/Timeline.md` lines, which stay one line long and link to the receipt.

## Failure checklist
- Receipts written from memory after the fact. Write them as the loops finish.
- "All good" with no loop numbers.
- Missing "Not done" lines, so the owner assumes something was saved or published.
- Including keys or personal data.

## Sources
- The vault CLAUDE.md ("Every result states actual artifacts, checks and remaining defects").
- [Studio operating contract](../../../14%20Studio%20Production/Studio%20Playbook/Studio%20operating%20contract.md) (referenced by the vault rules; not re-read today).
- This session's own runs.

## Evidence limits
The format is new. Use will show whether fields need trimming.

## Next exercise
Attach a receipt to the next real tool change, and ask the owner whether it is readable.

Related: [Track P index](INDEX.md) · [64 verification loops](64%20Verification%20loop%20library.md) · [65 prompt pack](65%20Claude%20prompt%20pack%20for%20tool%20use.md) · [F05 evidence states](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/05%20Hallucination%20control%20and%20evidence%20states.md)
