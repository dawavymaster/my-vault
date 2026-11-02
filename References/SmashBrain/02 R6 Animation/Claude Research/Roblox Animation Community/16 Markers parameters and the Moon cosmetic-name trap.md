---
title: "Markers, parameters and the Moon cosmetic-name trap"
tags: [research, animation, roblox, markers, events, track-h, claude-campaign]
date: 2026-10-25
---

# Markers, parameters and the Moon cosmetic-name trap

**Purpose:** add the community-discovered pitfalls to Track A's marker note ([A31](../R6%20Combat%20Animation/31%20Markers%20and%20hit-frame%20synchronization.md)), so hit, VFX and sound cues fire on the authored frame.

## Mechanism (own words)

Official:
- Animation events are **KeyframeMarkers**. Detect them with `track:GetMarkerReachedSignal("Name")`; the connected function receives the marker's parameter string.
- In the native editor the event track is hidden until "Show Animation Events". An event has a name and an optional **Parameter** string; the docs suggest packing several values as a comma-separated string and parsing it.
- Once created, an event name can be copied and pasted at other times (the docs' example: one `FootStep` marker reused on left and right foot contacts).
- `KeyframeReached` (older) fires on keyframes whose **name** is not the default "Keyframe". Names need not be unique, and cannot be set by script on an existing animation before it plays.

Community trap (DevForum 2948591, solved): in Moon Animator, the label you type when creating an event is **cosmetic**. `GetMarkerReachedSignal` only fires for the name and parameter entered in the event's side panel. The poster's "HitClimax" label never fired; the real name "Hit" did.

Other traps reported:
- Markers fire on the client that plays the track. Other clients must hear them through their own copy of the track ([client-side VFX](17%20Client-side%20VFX%20from%20AnimationPlayed.md)).
- The Moon guide's readers asked "how do I add markers?"; the official Moon basics video has a chapter "Adding Keyframe Markers" (4:19).

## Marker naming contract for SMASH (proposal)

| Marker | Parameter | Meaning |
|---|---|---|
| `Hit` | `"1"`, `"2"`... | Active frame of hit n in a string |
| `Vfx` | `"FistTrail,on"` | Start/stop a Forge emitter by name |
| `Sfx` | `"Whoosh"` | Play a sound id key |
| `Step` | `"L"` or `"R"` | Foot contact (dust, sound) |
| `Cancel` | `"open"` / `"close"` | Combo cancel window bounds |
| `Cam` | `"shake,0.4"` | Camera event |

Gameplay hit timing stays server-authoritative; markers drive presentation and are checked against server timing ([Track K](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) covers netcode).

## Failure checklist

- [ ] Event named in a cosmetic field only (Moon trap); verify with a print test.
- [ ] Gameplay damage driven solely by a client marker.
- [ ] VFX timed with `task.wait` instead of a marker.
- [ ] Marker parameters parsed without validation.

## Sources and what was read

- Roblox Animation events: https://create.roblox.com/docs/animation/events. Read in full.
- Roblox AnimationTrack (GetMarkerReachedSignal, KeyframeReached): https://create.roblox.com/docs/reference/engine/classes/AnimationTrack. Read.
- DevForum (lead): "GetMarkerReachedSignal not working [SOLVED]", https://devforum.roblox.com/t/2948591. Read.
- YouTube description: "Moon Animator 2 Basics - Official Tutorial", https://www.youtube.com/watch?v=q8tGNMo_jHg. Chapter list read.

## Evidence limits

How Eclipse names exported markers (and whether its VFX/Sound event types become KeyframeMarkers) is unverified; the Plugin Training notes flag the Eclipse-to-Forge bridge as unproven.

## Next exercise

Export a 1-second Eclipse clip with one event of each Eclipse type; print every marker name and parameter at runtime.

Related: [Track H index](INDEX.md) · [A31 markers](../R6%20Combat%20Animation/31%20Markers%20and%20hit-frame%20synchronization.md) · [Client-side VFX](17%20Client-side%20VFX%20from%20AnimationPlayed.md) · [Eclipse feature map](47%20Eclipse%20feature%20map%20from%20the%20official%20tutorial.md)
