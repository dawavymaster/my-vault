> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UFO for Eggs - Trailer Plan (V1)

Status: plan only. Nothing captured, nothing uploaded. Owner uploads the final file.

## 1. What the reference does
Reference: "Pop a Balloon RNG" trailer, 1280x720, 72 fps, H.264 + AAC, 26.1 s. Mean audio -22 dB, peak -7 dB (music bed, quiet). Analyzed with ffmpeg (1 fps frames plus a scene scan; cuts are mostly soft/in-camera, so few hard scene changes). Frames are in scratchpad `trailer_ref\` (sec_01..26.jpg, sheet.jpg).

| Time | Shot | Camera | Text |
|---|---|---|---|
| 0-2 | Player at spawn, yellow arrows beside him, palms, hut | Static, slight drift | none |
| 2-4 | Top-down map of floating islands | Freecam, high, slow pan | none |
| 4-5 | Place-turret placement UI + green ghost | Over-shoulder, follows player | game's own "Place Turret" |
| 5-6 | Start button + coin counter close-up | Push-in | game UI only |
| 6-9 | Wave 1 HUD, red balloon with HP bar, player swings sword | Low 3rd person, orbit | game UI HP |
| 9-11 | Base with turrets, upgrade panel | Freecam orbit | game UI |
| 11-12 | Skill-tree menu (dark bg) | Static UI | game UI |
| 12-16 | Fly-by past palm trunk, then cave + turret | Freecam dolly, fast then slow | none |
| 16-18 | Leaderboard wall, pan across | Slow pan, fade out | game sign |
| 18-19 | Black beat | - | - |
| 19-22 | Balloon rarity reveal (mystery -> white balloon) | Static, scale up | game's "1 in N" odds text |
| 22-26 | Logo on white, held | Static | logo only |

Pacing: 2-3 s per shot, 10-12 shots, UI cut-ins as accents, one black beat, 4 s logo hold. No voice, no lyrics, upbeat looping music. Text is almost entirely in-game UI; no ad claims.

## 2. Our trailer (target 24-28 s)
| # | Shot | Camera | Dur | Gameplay text |
|---|---|---|---|---|
| 1 | Hub: wide on clean hub, UFO lane, shops behind line | Freecam, slow dolly in | 3 s | none |
| 2 | Train: character on training pad, thrust bar filling | Scripted CFrame tween, low orbit | 2.5 s | in-game Thrust UI |
| 3 | Board: player steps into UFO / boards | Freecam over shoulder | 2 s | none |
| 4 | Meter: timing meter, tap at green | Static close on HUD + UFO | 2 s | in-game meter |
| 5 | Launch: UFO blasts off, trail | Tween, tracking chase then pull-up | 3 s | none |
| 6 | Extraction: beam lifts egg/animal | Freecam orbit around UFO | 3 s | in-game prompt only |
| 7 | Escape + guardian chase: Cluckgriff/Honkzilla behind UFO | Tween, rear chase, shake-free | 4 s | none |
| 8 | Return: UFO lands in hub | Wide static, then tween push | 2 s | none |
| 9 | Hatch: egg cracks, animal pops | Close freecam, slow push | 2.5 s | in-game hatch text |
| 10 | Pens + income: animals in pens, coin counter ticks | Freecam crane up | 2.5 s | in-game coins |
| 11 | Black beat (0.5 s) then logo hold | - | 0.5 + 3 s | logo only |

Use freecam for wides, scripted CFrame tweens (run in Studio play via execute_luau, Quad/Sine easing) for repeatable moves. Gameplay text stays to in-game UI only.

## 3. Roblox video rules checklist
- [ ] Real in-game gameplay only (Studio play footage counts; no mock-ups, no pre-rendered CGI)
- [ ] Freecam allowed; logo allowed
- [ ] No voice-over, no lyrics
- [ ] No claims, ads, calls to action, prices, "free", "best", ratings, social handles
- [ ] Gameplay text sparing, only what appears in game
- [ ] No external footage or third-party/unlicensed assets; audio from Roblox catalog or in-game only
- [ ] No other Roblox games' branding; no real-world brands
- [ ] Hide Studio UI, player names, dev stats, and cursor in the final crop
- [ ] 16:9, clean (no Roblox chat spam, no error popups)
- [ ] Owner reviews and uploads; we upload nothing

## 4. Capture method on this PC
1. Studio on screen (owner rule), Play (F5) in a clean place; set Studio window to 1920x1080 (View > Maximize, or resize), hide Output/Explorer.
2. Hide HUD clutter per shot via a capture script (execute_luau) if desired; keep game UI where the plan says so.
3. Freecam: Shift+P in play mode (Roblox built-in); WASD/QE to move, right-mouse to look, scroll for speed. Scripted shots: tween Camera.CFrame (CameraType Scriptable).
4. Record with ffmpeg gdigrab of the Studio window, 1080p 60 fps, to the scratchpad or `UFO for Eggs\trailer_raw\`:
```
ffmpeg -f gdigrab -framerate 60 -draw_mouse 0 -i title="Roblox Studio" -c:v libx264 -preset ultrafast -crf 16 -pix_fmt yuv420p raw_shotNN.mp4
```
(If the title match fails, use `-i desktop -offset_x/-offset_y -video_size 1920x1080`; or Windows Game Bar Win+Alt+R / OBS as fallback.) Record each shot separately, 2-3 s of handles at both ends. Test one short clip first; Studio frame rate dips (not 60) mean lower graphics settings or shorter shots.

## 5. ffmpeg edit recipe
1. Trim each raw clip to its duration (handles removed): `ffmpeg -ss 0.5 -t 3 -i raw_shot01.mp4 -c:v libx264 -crf 14 -r 60 s01.mp4`
2. Chain with 0.4 s crossfades (offsets = cumulative duration minus 0.4 per join):
```
ffmpeg -i s01.mp4 -i s02.mp4 -i s03.mp4 ... -filter_complex "[0][1]xfade=transition=fade:duration=0.4:offset=2.6[v1];[v1][2]xfade=transition=fade:duration=0.4:offset=4.7[v2];..." -map "[vN]" -c:v libx264 -crf 14 -pix_fmt yuv420p body.mp4
```
Use hard cuts (concat) on action beats (launch, escape), crossfades on calm beats.
3. Logo end card: logo PNG (transparent) from our existing approved art, 3 s hold, fade in from black:
```
ffmpeg -i body.mp4 -loop 1 -t 3 -i logo.png -filter_complex "[1]format=rgba,fade=in:st=0:d=0.6:alpha=1[l];color=c=black:s=1920x1080:d=3[bg];[bg][l]overlay=(W-w)/2:(H-h)/2[end];[0][end]concat=n=2:v=1:a=0" -c:v libx264 -crf 14 -pix_fmt yuv420p final_silent.mp4
```
Optional small logo watermark on shot 1: `overlay=W-w-40:40:enable='between(t,0,3)'`.
4. Audio: no lyrics or voice. Music comes from the Roblox catalog (owner adds it in-game so it records as game audio) or we leave in-game audio as is. We do not download or add outside music. If the owner supplies catalog audio as a file, mux with fade: `-af "afade=t=in:d=1,afade=t=out:st=T-1.5:d=1.5"`.
5. Export: 1920x1080, 60 fps, H.264 crf 16, AAC 192k, under Roblox's size limit; final length 24-30 s.
