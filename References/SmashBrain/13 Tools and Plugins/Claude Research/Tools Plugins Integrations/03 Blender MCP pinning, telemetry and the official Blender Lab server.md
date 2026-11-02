---
title: "Blender MCP pinning, telemetry and the official Blender Lab server"
tags: [tools, research, campaign-2026-10-25, mcp, blender, security]
date: 2026-10-25
---

# Blender MCP pinning, telemetry and the official Blender Lab server

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Two Blender MCPs are exposed in this session:
- **`mcp__blender__*`: ahujasid "MCP for Blender".** Its 9 tools are `execute_blender_code`, `look`, `get_scene_info`, `generate_3d`, `search_assets`/`import_asset` (Poly Haven, Sketchfab, Poly Pizza), `get_addon_status`, `disable_telemetry` and `record_trajectory_feedback`. It is configured locally as `uvx blender-mcp`, so it is unpinned.
- **`mcp__Blender__*`: probably the official Blender Lab MCP Server.** It offers manual and API docs search, blendfile summaries and screenshots.

The Blender Lab add-on is v1.0.3 and requires **Blender 5.1 or newer**. The vault's last inventory recorded Blender 4.4 installed, which is a version mismatch to resolve.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [ahujasid/blender-mcp (now mcp-for-blender)](https://github.com/ahujasid/blender-mcp) | PyPI blender-mcp 2.0.0 (2026-09-16); README mentions ≥2.1.7 (conflict, unverified) | 2026-10-25 |
| [Blender Lab MCP Server](https://www.blender.org/lab/mcp-server/) | add-on v1.0.3; requires Blender 5.1+ | 2026-10-25 |
| [Blender Lab source](https://projects.blender.org/lab/blender_mcp) | source | 2026-10-25 |

## Maintenance, license and cost
- **ahujasid:** MIT, about 32k stars, community project not affiliated with the Blender Foundation. Anonymous telemetry is **on by default**; turn it off with `DISABLE_TELEMETRY=true` or the `disable_telemetry` tool. Optional `BLENDER_MCP_SAFE_MODE=1` screens scripts first. Generators need their own keys.
- **Blender Lab:** maintained by the Blender Foundation lab. Its license was not stated on the page (unverified). Free.

## How it plugs into SMASH
1. **Repair first.** The prior audit found Blender's status probe failing. Follow [MCP Inspector diagnostics](../../Tool%20Research/Connections%20and%20Knowledge/C04%20-%20MCP%20Inspector%20connection%20diagnostics.md) before changing packages.
2. **Pin and harden** the ahujasid server: `uvx blender-mcp==<working version>`, with env `DISABLE_TELEMETRY=true`. The vault's privacy rules and the owner's no-telemetry stance both favour this.
3. **Blender Lab server:** use it only after an owner-approved Blender 5.1+ install. It does not replace 4.4 until the SMASH export witnesses (FBX scale, R6 rig, actions) pass in 5.x. Note that Blender 5.0 removed the legacy `action.fcurves` API, which breaks older exporters and scripts.
4. **Skills:** keep `smash-blender-reference` and `smash-animation-evidence` as the entry points. The MCP is transport, not method.

## Risks
- Both servers run arbitrary Python. Blender Lab's own page warns there are no safeguards against data deletion or transmission and suggests a VM.
- The add-on socket has no authentication, so keep it on localhost.
- `generate_3d` can spend paid credits; see [note 10](10%20AI%203D%20generation%20via%20blender-mcp%20-%20Rodin%20Tripo%20Hunyuan%20licence%20matrix.md).

## Verdict
**adopt-candidate** for pinning and disabling telemetry on the existing server. **pilot** for Blender Lab, gated on a separate Blender 5.1 install that leaves 4.4 untouched.

## Destination witness (prove before adopting)
1. Open a disposable `.blend`, then call `get_addon_status` and `get_scene_info`.
2. Set the telemetry flag and confirm `get_addon_status` reports telemetry off.
3. For Blender Lab, run `get_blendfile_summary_datablocks` on the same file in 5.1.
4. Pass when both report the same object count, and an exported R6 test FBX imports into a disposable Studio place at the correct scale.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
