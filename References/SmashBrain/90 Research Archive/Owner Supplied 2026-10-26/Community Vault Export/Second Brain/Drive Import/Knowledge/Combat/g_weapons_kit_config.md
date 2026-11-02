> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-combat
source: "Google Drive folder 'aihivemind' (brain/combat), imported 2026-10-23, scrubbed"
---
# Weapons Kit and Loot Rarity Setup
Skills: [[skill_combat]] (+ [[skill_scripting_luau]], [[skill_progression_economy]])
Source: `roblox-docs/resources/weapons-kit`, `resources/battle-royale/pickup-system`, `resources/battle-royale/installation-and-setup`
- Move the WeaponsSystem folder to ServerScriptService; it holds Assets, Configuration, Libraries, WeaponTypes, server/client scripts, NetworkingCallbacks, WeaponData.
- Each Tool has a Configuration folder of values: AmmoCapacity, HitDamage, ShotCooldown, MaxSpread, RecoilMin/Max, GravityFactor, MuzzleFlashSize, TotalRecoilMax.
- Weapon model parts: Bolt, Magazine, Handle; attachments TipAttachment, CasingEjectPoint, MuzzleFlash; sounds Fired/Reload; WeldConstraint/Motor6D for moving bolt.
- Weapon types: pistol, auto rifle, SMG, shotgun, sniper, crossbow, grenade/rocket launcher, railgun.
- Rarity colors (battle royale): Common gray, Uncommon blue, Rare green, Epic purple, Legendary gold, Special red.
- Pickups: WeaponPickup spawners in Workspace; item models in ReplicatedStorage Pickups/Weapons folders; ProximityPrompt-style label shows name + rarity.
- Battle royale places: Lobby + Gameplay + queue places, MainConfiguration module; storm shrinks safe zone.
- Validate hits on server; client only shows effects.
Related: [[g_developer_modules_setup]] · [[g_perf_case_study_patterns]]
Linked from: [[i_raycasting_params]] · [[j_server_security_validation]]
