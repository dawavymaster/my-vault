> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: prompt
updated: 2026-10-23
---
# Studio queue (several Studio seats waiting for one Studio)

1. Append one line, `<seat name> <time>`, to `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs\studio.next`.
2. Wait until `studio.lock` is missing or stale (more than 10 minutes old) AND your line is the first one in `studio.next`. Check about once a minute with a cheap shell loop; don't spend tokens polling.
3. Take the lock atomically: write `studio.lock` with your seat name and the time, and remove your line from `studio.next`.
4. Your turn lasts **25 minutes at most**. Refresh the lock every 5 minutes. Don't install code unless your prompt says so; play what is installed.
5. When you're done or your time is up, stop Play, leave UfoFreshTest TRUE, save with `SaveStudio.ps1 "Ufo For Eggs"` (never publish), and delete `studio.lock`.
6. If you need more time, re-queue at the end of `studio.next`.

- **Kill your watcher (2026-10-24 lesson):** before you report done, stop every background lock-watcher loop you started, and remove your own studio.next line. Orphaned watchers re-took the lock 3 times after their seat had finished, which blocked the queue. A watcher must exit after it takes the lock once.
