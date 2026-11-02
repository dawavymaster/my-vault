> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: prompt
updated: 2026-10-22
---
# Rules every seat follows (read once, then your seat file)

- **Vault first, every task (owner 2026-10-24):** before deciding or coding, read the newest lines of `DECISIONS.md`, the ORDER files, the matching `OWNER_FEEDBACK_*`, `audits\` and `references\` notes, and `Reference Images\`. Also grep the creator lessons for your topic: `C:\Users\<user>\Notes\Roblox\Second Brain\Lessons\`, `Second Brain\TikTok\`, `Growth\`, `Roblox Wiki\`, `Roblox Dev\`. Cite the note you used in your report. The vault beats memory and guesses. Log every decision back to `DECISIONS.md` and `STATUS.md`.
- **Skills:** load `ufo-for-eggs-dev` plus the skills your seat file lists. Code is in `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs`; read `AGENT_BRIEF.md` and the relevant section of `CONTRACT.md`.
- **Saving tokens:** run `graphify query` or grep first, then read line ranges. Never read whole big files or MASTER_PROMPT_FULL.
- **File ownership:** edit only the files you own. If a fix is needed in someone else's file, report the exact change.
- **Commits:** commit only your hunks (a cut-down patch plus `git apply --cached` if the file is shared). Never wait for a clean tree. The message ends with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- **Shared tree:** NEVER run `git stash`, `git reset`, `git checkout -- <file>` or `git clean` on the shared working tree; other seats' uncommitted work lives there. Stage your own hunks only (2026-10-23 lesson).
- **Checks:** `local\check.ps1` must print CHECK PASS before you commit. Add selftests for new logic.
- **Owner coding rules (2026-10-24):**
  1. Never assume code works because you wrote it. Run it, test it, and verify the fix before calling it done.
  2. Read the existing code (owner and callers) before changing it.
  3. Make the smallest change that fully solves the problem.
- **Honesty:** label every result VERIFIED (how), UNVERIFIED or ASSUMED. "Coded" is not "verified".
- **HARD rules:**
  - no uploads of any kind, no publishing, no new paid products
  - keys never printed, never touch Lighting or Sky
  - Studio stays on screen, and only the studio.lock holder touches Studio
- **Owner taste:**
  - copy Throw an Egg where it fits
  - text short and sweet
  - nothing bland or AI-looking
  - clean and consistent, kid-friendly
  - tap targets at least 44 px
- **Owner removals that never come back:** the podium, the pencil, Quests, Mails, the Money Boost row, the next-event timer, the UFO under-glow, overhead egg text, outskirt mountains/terrain/baseplate, wheel lights.
- **Finishing:** mark your ORDER or audit rows DONE with the commit hash, and add one STATUS.md line. Report to the lead in the word limit you were given (default 80): changes, new API names, tests, leftovers.
