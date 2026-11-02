---
title: "Rokit toolchain pinning recipe"
tags: [tools, toolchain, rokit, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Rokit toolchain pinning recipe

## Purpose
Keep every command-line tool (Rojo, selene, StyLua, Lune, Wally, jest-roblox-cli) at a known version, both on this PC and in CI. Then a recipe tested today still behaves the same next month.

## Mechanism
Rokit is a toolchain manager: it is to Roblox CLI tools what nvm is to Node. A `rokit.toml` lists tools as `owner/repo@version`. `rokit install` fetches exactly those versions, and per-project files override the global one. It reads Foreman and Aftman manifests too.

Its commands are:
- `rokit init`, `add`, `list`, `install`, `update`;
- `authenticate`, which needs a GitHub token to lift rate limits;
- `self-update`, `self-install`.

This PC already has Rokit, with binaries in `~/.rokit/bin`: rojo.exe, selene.exe, stylua.exe.

## Versions seen 2026-10-25
| Tool | Local | Upstream latest (release redirect) |
| --- | --- | --- |
| Rojo | 7.7.1 | v7.7.1 |
| selene | 0.32.0 | 0.32.0 |
| StyLua | 2.5.2 | v2.6.0 |
| Rokit | present | v1.2.0 |
| Lune | not installed | v0.11.1 |
| Wally | not installed | v0.3.2 |
| luau-lsp | not installed | 1.70.1 |
| jest-roblox-cli | not installed | v0.4.9 (community) |

## Recipe: a project manifest (proposal, not applied)
```toml
# rokit.toml at the SMASH tooling root
[tools]
rojo = "rojo-rbx/rojo@7.7.1"
selene = "Kampfkarren/selene@0.32.0"
stylua = "JohnnyMorganz/StyLua@2.5.2"   # bump to 2.6.0 only after a reviewed format diff (note 26)
# lune = "lune-org/lune@0.11.1"        # add when a Lune recipe is approved (note 27)
```
Then:
```powershell
rokit install        # installs exactly the pinned versions
rokit list           # verify
rojo --version; selene --version; stylua --version
```
Installing or adding tools needs owner approval. This research only wrote the proposal.

## Applying it to SMASH
- The Roblox docs' own example manifest pins `rojo-rbx/rojo@7.6.1`, `upliftgames/wally@0.3.2` and `lune-org/lune@0.10.4`. Those are older than today's releases, so don't copy doc versions blindly.
- Roblox's CI demo still uses Foreman with Rojo 7.4.1, selene 0.24.0 and StyLua 0.16.0. Rokit can read that `foreman.toml`, but pin current versions for SMASH.
- In GitHub Actions, `CompeyDev/setup-rokit@v0.2.1` installs from the same manifest ([40](40%20GitHub%20Actions%20lint%20and%20format%20workflow.md)).

## Failure checklist
- Unpinned `@latest`-style usage (the same mistake as the community Studio MCP).
- Mixing global and project manifests without knowing which one wins. Run `rokit list` inside the project folder.
- Bumping StyLua without a format-diff review, which produces noisy diffs across 1100+ scripts.
- Hitting GitHub rate limits in CI. setup-rokit passes `github.token` by default.
- Running the Rokit installer script (`irm ... | iex`) without approval. That downloads and runs remote code.

## Sources
- [Rokit README](https://github.com/rojo-rbx/rokit): raw read 2026-10-25; covers commands, Foreman/Aftman compatibility and the install options.
- [Roblox third-party tools page](https://create.roblox.com/docs/projects/external-tools): Rokit explanation and example `rokit.toml`, raw read.
- Release redirects for each repo at `github.com/<repo>/releases/latest`, read 2026-10-25.
- [Roblox/place-ci-cd-demo foreman.toml](https://github.com/Roblox/place-ci-cd-demo).
- Local `--version` outputs.

## Evidence limits
The proposed manifest wasn't written into the project or installed. Upstream versions come from release redirects, not changelogs, except Rojo's ([23](23%20Rojo%20build%20and%20serve%20for%20a%20partially%20managed%20SMASH.md)).

## Next exercise
With approval, place the manifest in a tooling folder (not the game place) and run `rokit install`. Confirm the versions match the table.

Related: [Track P index](INDEX.md) · [C40 version refresh](../Tools%20Plugins%20Integrations/40%20Toolchain%20version%20refresh%20-%20Lune%20StyLua%20selene%20luau-lsp%20Rokit.md) · [25 selene](25%20selene%20lint%20recipe.md) · [26 StyLua](26%20StyLua%20format%20recipe.md)
