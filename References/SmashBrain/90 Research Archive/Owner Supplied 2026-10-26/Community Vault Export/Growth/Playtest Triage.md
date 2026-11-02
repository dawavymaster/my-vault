> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Playtest Triage

Turn raw playtest notes / Discord feedback into prioritized bug + balance lists. Coding stays with Claude. Complements Testing and QA. From Grok Bot **Playtest Triage**.

## Dump format (what to paste)

**Preferred sources**
- Discord paste/export (channel + timestamps if available)
- Session notes (bullets fine)
- Video: timestamps + one-line "what happens" (full clip optional)

**Per note, aim for**
- What happened vs expected
- Severity gut-check: blocks play / annoying / polish
- Repro steps, or "once only"
- Platform: PC / mobile / console (if known)
- Build / place version (if known)

**Cadence**
- After each playtest session, or 1–2×/week Discord sweeps
- Raw dumps OK — don't polish before sending

## Triage table template

| Priority | Type | Issue | Notes / repro |
| --- | --- | --- | --- |
| High | Bug |  |  |
| High | Balance |  |  |
| Medium | Bug |  |  |
| Medium | UX |  |  |
| Medium | Balance |  |  |

**Priority**
- **High** — softlock, data loss, broken core loop, severe combat/economy break
- **Medium** — friction, unclear UX, tuning that hurts feel but doesn't block play

**Type**
- Bug | Balance | UX

## Output habit
- Keep lists for the user / Claude — no code
- Include repro when possible; mark once-only clearly
