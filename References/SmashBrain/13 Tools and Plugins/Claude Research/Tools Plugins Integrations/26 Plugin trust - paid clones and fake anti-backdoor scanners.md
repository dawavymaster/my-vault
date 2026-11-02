---
title: "Plugin trust - paid clones and fake anti-backdoor scanners"
tags: [tools, research, campaign-2026-10-25, plugin, security, studio]
date: 2026-10-25
---

# Plugin trust - paid clones and fake anti-backdoor scanners

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
This is a cross-cutting finding from searching the Creator Store on 2026-10-25.

**Paid "Pro+" clones.** Paid copies of popular *free* plugins are on sale, all at $4.99, uploaded in 2026, with 0 votes:
- **Velphyx_Elite1:** Archimedes X Pro, RigEdit Lite Pro+, AutoScale Lite Pro+, Interface Tools Pro+, Codify Pro, Brushtool Pro+.
- **VeltraxisStudio:** Tag Editor Pro+, Reclass Classic Pro+, UI Labs Pro+.

**Keyword-stuffed free copies.** Accounts that look new uploaded these on 2026-10-24.

**Scanner traps.** "Anti-backdoor" scanner plugins with 0 votes keep appearing. The best-known, Ro-Defender (142273772), was last updated 2023-10-25 and has many re-uploads by other accounts.

**Verified badges don't help.** The clone accounts also carry the verified-creator badge.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Creator Store search (toolbox-service API)](https://create.roblox.com/store/plugins) | search results | 2026-10-25 |
| [Ro-Defender (142273772)](https://create.roblox.com/store/asset/142273772) | updated 2023-10-25 | 2026-10-25 |
| [Deprecated PluginManager toolbar oddity](https://devforum.roblox.com/t/4921881) | 2026-10-08 | 2026-10-25 |

## Maintenance, license and cost
This is a policy, not a tool, so it is free.

## How it plugs into SMASH
1. **Allowlist.** Add a plugin allowlist to the vault: exact asset id, creator and date approved. Track C notes 17–25 supply the ids. Anything not on it is not installed.
2. **Pre-install checklist** for the owner:
   - The creator name matches the original author.
   - The vote count is high.
   - The id matches the allowlist.
   - Check the permissions requested (HTTP, script injection) against what the plugin needs.
3. **After installing:**
   - Run Claude's `grep_scripts` and `script_grep` for `require(` with numeric ids, `getfenv` and long obfuscated strings.
   - Run `studio-debug` read-only checks.
4. **Never install a scanner plugin to look for backdoors.** Fake scanners are a known delivery method; Claude's grep is the scanner.
5. **2026 server authority:** one developer reports that enabling it removed attributes some popular plugins rely on, which broke them (https://devforum.roblox.com/t/4729605). Re-test plugins after engine changes.

## Risks
Backdoored plugins can insert scripts into the live place, steal the place file, or inject `require()` loaders.

## Verdict
**adopt-candidate** (policy). This is the highest-value Studio-plugin finding.

## Destination witness (prove before adopting)
After any approved plugin install, run a grep for `require%(%d+%)` and `getfenv` across the place with `grep_scripts`. Pass when there are zero new hits compared with a pre-install baseline saved in the vault.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
