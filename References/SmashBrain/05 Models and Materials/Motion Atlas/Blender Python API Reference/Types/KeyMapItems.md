---
title: "bpy.types.KeyMapItems"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.KeyMapItems.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.KeyMapItems

[Archive index](../INDEX.md) · [Subject route](../Subjects/Interface%20Editors%20and%20Input.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [KeyMapItems](https://docs.blender.org/api/4.4/bpy.types.KeyMapItems.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `KeyMapItems`
- Python name exposed in `bpy.types`: `KeyMapItems`
- RNA display name: KeyMap Items

Collection of keymap items

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_wm.cc:2737](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2737) · [preserved source](../Sources/source/blender/makesrna/intern/rna_wm.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.
No additional properties are defined at this RNA level. See inherited members below.

## Functions defined at this RNA level


### function new

new

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter idname

_No description is exposed for this field in this RNA snapshot._

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

#### parameter type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` |  |  | 0 |
| `LEFTMOUSE` | Left Mouse | LMB | 1 |
| `MIDDLEMOUSE` | Middle Mouse | MMB | 2 |
| `RIGHTMOUSE` | Right Mouse | RMB | 3 |
| `BUTTON4MOUSE` | Button4 Mouse | MB4 | 7 |
| `BUTTON5MOUSE` | Button5 Mouse | MB5 | 8 |
| `BUTTON6MOUSE` | Button6 Mouse | MB6 | 18 |
| `BUTTON7MOUSE` | Button7 Mouse | MB7 | 19 |
| `PEN` | Pen |  | 26 |
| `ERASER` | Eraser |  | 27 |
| `MOUSEMOVE` | Mouse Move | MsMov | 4 |
| `INBETWEEN_MOUSEMOVE` | In-between Move | MsSubMov | 17 |
| `TRACKPADPAN` | Mouse/Trackpad Pan | MsPan | 14 |
| `TRACKPADZOOM` | Mouse/Trackpad Zoom | MsZoom | 15 |
| `MOUSEROTATE` | Mouse/Trackpad Rotate | MsRot | 16 |
| `MOUSESMARTZOOM` | Mouse/Trackpad Smart Zoom | MsSmartZoom | 23 |
| `WHEELUPMOUSE` | Wheel Up | WhUp | 10 |
| `WHEELDOWNMOUSE` | Wheel Down | WhDown | 11 |
| `WHEELINMOUSE` | Wheel In | WhIn | 12 |
| `WHEELOUTMOUSE` | Wheel Out | WhOut | 13 |
| `A` | A |  | 97 |
| `B` | B |  | 98 |
| `C` | C |  | 99 |
| `D` | D |  | 100 |
| `E` | E |  | 101 |
| `F` | F |  | 102 |
| `G` | G |  | 103 |
| `H` | H |  | 104 |
| `I` | I |  | 105 |
| `J` | J |  | 106 |
| `K` | K |  | 107 |
| `L` | L |  | 108 |
| `M` | M |  | 109 |
| `N` | N |  | 110 |
| `O` | O |  | 111 |
| `P` | P |  | 112 |
| `Q` | Q |  | 113 |
| `R` | R |  | 114 |
| `S` | S |  | 115 |
| `T` | T |  | 116 |
| `U` | U |  | 117 |
| `V` | V |  | 118 |
| `W` | W |  | 119 |
| `X` | X |  | 120 |
| `Y` | Y |  | 121 |
| `Z` | Z |  | 122 |
| `ZERO` | 0 |  | 48 |
| `ONE` | 1 |  | 49 |
| `TWO` | 2 |  | 50 |
| `THREE` | 3 |  | 51 |
| `FOUR` | 4 |  | 52 |
| `FIVE` | 5 |  | 53 |
| `SIX` | 6 |  | 54 |
| `SEVEN` | 7 |  | 55 |
| `EIGHT` | 8 |  | 56 |
| `NINE` | 9 |  | 57 |
| `LEFT_CTRL` | Left Ctrl | CtrlL | 212 |
| `LEFT_ALT` | Left Alt | AltL | 213 |
| `LEFT_SHIFT` | Left Shift | ShiftL | 217 |
| `RIGHT_ALT` | Right Alt | AltR | 214 |
| `RIGHT_CTRL` | Right Ctrl | CtrlR | 215 |
| `RIGHT_SHIFT` | Right Shift | ShiftR | 216 |
| `OSKEY` | OS Key | Cmd | 172 |
| `APP` | Application | App | 178 |
| `GRLESS` | Grless |  | 173 |
| `ESC` | Esc |  | 218 |
| `TAB` | Tab |  | 219 |
| `RET` | Return | Enter | 220 |
| `SPACE` | Space Bar | Spacebar | 221 |
| `LINE_FEED` | Line Feed |  | 222 |
| `BACK_SPACE` | Backspace | BkSpace | 223 |
| `DEL` | Delete | Del | 224 |
| `SEMI_COLON` | ; |  | 225 |
| `PERIOD` | . |  | 226 |
| `COMMA` | , |  | 227 |
| `QUOTE` | " |  | 228 |
| `ACCENT_GRAVE` | ` |  | 229 |
| `MINUS` | - |  | 230 |
| `PLUS` | + |  | 231 |
| `SLASH` | / |  | 232 |
| `BACK_SLASH` | \ |  | 233 |
| `EQUAL` | = |  | 234 |
| `LEFT_BRACKET` | [ |  | 235 |
| `RIGHT_BRACKET` | ] |  | 236 |
| `LEFT_ARROW` | Left Arrow | ← | 137 |
| `DOWN_ARROW` | Down Arrow | ↓ | 138 |
| `RIGHT_ARROW` | Right Arrow | → | 139 |
| `UP_ARROW` | Up Arrow | ↑ | 140 |
| `NUMPAD_2` | Numpad 2 | Pad2 | 152 |
| `NUMPAD_4` | Numpad 4 | Pad4 | 154 |
| `NUMPAD_6` | Numpad 6 | Pad6 | 156 |
| `NUMPAD_8` | Numpad 8 | Pad8 | 158 |
| `NUMPAD_1` | Numpad 1 | Pad1 | 151 |
| `NUMPAD_3` | Numpad 3 | Pad3 | 153 |
| `NUMPAD_5` | Numpad 5 | Pad5 | 155 |
| `NUMPAD_7` | Numpad 7 | Pad7 | 157 |
| `NUMPAD_9` | Numpad 9 | Pad9 | 159 |
| `NUMPAD_PERIOD` | Numpad . | Pad. | 199 |
| `NUMPAD_SLASH` | Numpad / | Pad/ | 161 |
| `NUMPAD_ASTERIX` | Numpad * | Pad* | 160 |
| `NUMPAD_0` | Numpad 0 | Pad0 | 150 |
| `NUMPAD_MINUS` | Numpad - | Pad- | 162 |
| `NUMPAD_ENTER` | Numpad Enter | PadEnter | 163 |
| `NUMPAD_PLUS` | Numpad + | Pad+ | 164 |
| `F1` | F1 |  | 300 |
| `F2` | F2 |  | 301 |
| `F3` | F3 |  | 302 |
| `F4` | F4 |  | 303 |
| `F5` | F5 |  | 304 |
| `F6` | F6 |  | 305 |
| `F7` | F7 |  | 306 |
| `F8` | F8 |  | 307 |
| `F9` | F9 |  | 308 |
| `F10` | F10 |  | 309 |
| `F11` | F11 |  | 310 |
| `F12` | F12 |  | 311 |
| `F13` | F13 |  | 312 |
| `F14` | F14 |  | 313 |
| `F15` | F15 |  | 314 |
| `F16` | F16 |  | 315 |
| `F17` | F17 |  | 316 |
| `F18` | F18 |  | 317 |
| `F19` | F19 |  | 318 |
| `F20` | F20 |  | 319 |
| `F21` | F21 |  | 320 |
| `F22` | F22 |  | 321 |
| `F23` | F23 |  | 322 |
| `F24` | F24 |  | 323 |
| `PAUSE` | Pause |  | 165 |
| `INSERT` | Insert | Ins | 166 |
| `HOME` | Home |  | 167 |
| `PAGE_UP` | Page Up | PgUp | 168 |
| `PAGE_DOWN` | Page Down | PgDown | 169 |
| `END` | End |  | 170 |
| `MEDIA_PLAY` | Media Play/Pause | ⏯ | 174 |
| `MEDIA_STOP` | Media Stop | ⏹ | 175 |
| `MEDIA_FIRST` | Media First | ⏮ | 176 |
| `MEDIA_LAST` | Media Last | ⏭ | 177 |
| `TEXTINPUT` | Text Input | TxtIn | -2 |
| `WINDOW_DEACTIVATE` | Window Deactivate |  | 260 |
| `TIMER` | Timer | Tmr | 272 |
| `TIMER0` | Timer 0 | Tmr0 | 273 |
| `TIMER1` | Timer 1 | Tmr1 | 274 |
| `TIMER2` | Timer 2 | Tmr2 | 275 |
| `TIMER_JOBS` | Timer Jobs | TmrJob | 276 |
| `TIMER_AUTOSAVE` | Timer Autosave | TmrSave | 277 |
| `TIMER_REPORT` | Timer Report | TmrReport | 278 |
| `TIMERREGION` | Timer Region | TmrReg | 279 |
| `NDOF_MOTION` | NDOF Motion | NdofMov | 400 |
| `NDOF_BUTTON_MENU` | NDOF Menu | NdofMenu | 401 |
| `NDOF_BUTTON_FIT` | NDOF Fit | NdofFit | 402 |
| `NDOF_BUTTON_TOP` | NDOF Top | Ndof↑ | 403 |
| `NDOF_BUTTON_BOTTOM` | NDOF Bottom | Ndof↓ | 404 |
| `NDOF_BUTTON_LEFT` | NDOF Left | Ndof← | 405 |
| `NDOF_BUTTON_RIGHT` | NDOF Right | Ndof→ | 406 |
| `NDOF_BUTTON_FRONT` | NDOF Front | NdofFront | 407 |
| `NDOF_BUTTON_BACK` | NDOF Back | NdofBack | 408 |
| `NDOF_BUTTON_ISO1` | NDOF Isometric 1 | NdofIso1 | 409 |
| `NDOF_BUTTON_ISO2` | NDOF Isometric 2 | NdofIso2 | 410 |
| `NDOF_BUTTON_ROLL_CW` | NDOF Roll CW | NdofRCW | 411 |
| `NDOF_BUTTON_ROLL_CCW` | NDOF Roll CCW | NdofRCCW | 412 |
| `NDOF_BUTTON_SPIN_CW` | NDOF Spin CW | NdofSCW | 413 |
| `NDOF_BUTTON_SPIN_CCW` | NDOF Spin CCW | NdofSCCW | 414 |
| `NDOF_BUTTON_TILT_CW` | NDOF Tilt CW | NdofTCW | 415 |
| `NDOF_BUTTON_TILT_CCW` | NDOF Tilt CCW | NdofTCCW | 416 |
| `NDOF_BUTTON_ROTATE` | NDOF Rotate | NdofRot | 417 |
| `NDOF_BUTTON_PANZOOM` | NDOF Pan/Zoom | NdofPanZoom | 418 |
| `NDOF_BUTTON_DOMINANT` | NDOF Dominant | NdofDom | 419 |
| `NDOF_BUTTON_PLUS` | NDOF Plus | Ndof+ | 420 |
| `NDOF_BUTTON_MINUS` | NDOF Minus | Ndof- | 421 |
| `NDOF_BUTTON_V1` | NDOF View 1 | NdofView1 | 422 |
| `NDOF_BUTTON_V2` | NDOF View 2 | NdofView2 | 423 |
| `NDOF_BUTTON_V3` | NDOF View 3 | NdofView3 | 424 |
| `NDOF_BUTTON_SAVE_V1` | NDOF Save View 1 | NdofSaveView1 | 446 |
| `NDOF_BUTTON_SAVE_V2` | NDOF Save View 2 | NdofSaveView2 | 447 |
| `NDOF_BUTTON_SAVE_V3` | NDOF Save View 3 | NdofSaveView3 | 448 |
| `NDOF_BUTTON_1` | NDOF Button 1 | NdofB1 | 426 |
| `NDOF_BUTTON_2` | NDOF Button 2 | NdofB2 | 427 |
| `NDOF_BUTTON_3` | NDOF Button 3 | NdofB3 | 428 |
| `NDOF_BUTTON_4` | NDOF Button 4 | NdofB4 | 429 |
| `NDOF_BUTTON_5` | NDOF Button 5 | NdofB5 | 430 |
| `NDOF_BUTTON_6` | NDOF Button 6 | NdofB6 | 431 |
| `NDOF_BUTTON_7` | NDOF Button 7 | NdofB7 | 432 |
| `NDOF_BUTTON_8` | NDOF Button 8 | NdofB8 | 433 |
| `NDOF_BUTTON_9` | NDOF Button 9 | NdofB9 | 434 |
| `NDOF_BUTTON_10` | NDOF Button 10 | NdofB10 | 435 |
| `NDOF_BUTTON_11` | NDOF Button 11 | NdofB11 | 436 |
| `NDOF_BUTTON_12` | NDOF Button 12 | NdofB12 | 437 |
| `ACTIONZONE_AREA` | ActionZone Area | AZone Area | 20480 |
| `ACTIONZONE_REGION` | ActionZone Region | AZone Region | 20481 |
| `ACTIONZONE_FULLSCREEN` | ActionZone Fullscreen | AZone FullScr | 20497 |
| `XR_ACTION` | XR Action |  | 20528 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter value

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NOTHING"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ANY` | Any |  | -1 |
| `PRESS` | Press |  | 1 |
| `RELEASE` | Release |  | 2 |
| `CLICK` | Click |  | 3 |
| `DOUBLE_CLICK` | Double Click |  | 4 |
| `CLICK_DRAG` | Click Drag |  | 5 |
| `NOTHING` | Nothing |  | 0 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter any

_No description is exposed for this field in this RNA snapshot._

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

#### parameter shift

_No description is exposed for this field in this RNA snapshot._

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1`
- `hard_max`: `1`
- `soft_min`: `-1`
- `soft_max`: `1`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter ctrl

_No description is exposed for this field in this RNA snapshot._

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1`
- `hard_max`: `1`
- `soft_min`: `-1`
- `soft_max`: `1`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter alt

_No description is exposed for this field in this RNA snapshot._

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1`
- `hard_max`: `1`
- `soft_min`: `-1`
- `soft_max`: `1`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter oskey

_No description is exposed for this field in this RNA snapshot._

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1`
- `hard_max`: `1`
- `soft_min`: `-1`
- `soft_max`: `1`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter key_modifier

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` |  |  | 0 |
| `LEFTMOUSE` | Left Mouse | LMB | 1 |
| `MIDDLEMOUSE` | Middle Mouse | MMB | 2 |
| `RIGHTMOUSE` | Right Mouse | RMB | 3 |
| `BUTTON4MOUSE` | Button4 Mouse | MB4 | 7 |
| `BUTTON5MOUSE` | Button5 Mouse | MB5 | 8 |
| `BUTTON6MOUSE` | Button6 Mouse | MB6 | 18 |
| `BUTTON7MOUSE` | Button7 Mouse | MB7 | 19 |
| `PEN` | Pen |  | 26 |
| `ERASER` | Eraser |  | 27 |
| `MOUSEMOVE` | Mouse Move | MsMov | 4 |
| `INBETWEEN_MOUSEMOVE` | In-between Move | MsSubMov | 17 |
| `TRACKPADPAN` | Mouse/Trackpad Pan | MsPan | 14 |
| `TRACKPADZOOM` | Mouse/Trackpad Zoom | MsZoom | 15 |
| `MOUSEROTATE` | Mouse/Trackpad Rotate | MsRot | 16 |
| `MOUSESMARTZOOM` | Mouse/Trackpad Smart Zoom | MsSmartZoom | 23 |
| `WHEELUPMOUSE` | Wheel Up | WhUp | 10 |
| `WHEELDOWNMOUSE` | Wheel Down | WhDown | 11 |
| `WHEELINMOUSE` | Wheel In | WhIn | 12 |
| `WHEELOUTMOUSE` | Wheel Out | WhOut | 13 |
| `A` | A |  | 97 |
| `B` | B |  | 98 |
| `C` | C |  | 99 |
| `D` | D |  | 100 |
| `E` | E |  | 101 |
| `F` | F |  | 102 |
| `G` | G |  | 103 |
| `H` | H |  | 104 |
| `I` | I |  | 105 |
| `J` | J |  | 106 |
| `K` | K |  | 107 |
| `L` | L |  | 108 |
| `M` | M |  | 109 |
| `N` | N |  | 110 |
| `O` | O |  | 111 |
| `P` | P |  | 112 |
| `Q` | Q |  | 113 |
| `R` | R |  | 114 |
| `S` | S |  | 115 |
| `T` | T |  | 116 |
| `U` | U |  | 117 |
| `V` | V |  | 118 |
| `W` | W |  | 119 |
| `X` | X |  | 120 |
| `Y` | Y |  | 121 |
| `Z` | Z |  | 122 |
| `ZERO` | 0 |  | 48 |
| `ONE` | 1 |  | 49 |
| `TWO` | 2 |  | 50 |
| `THREE` | 3 |  | 51 |
| `FOUR` | 4 |  | 52 |
| `FIVE` | 5 |  | 53 |
| `SIX` | 6 |  | 54 |
| `SEVEN` | 7 |  | 55 |
| `EIGHT` | 8 |  | 56 |
| `NINE` | 9 |  | 57 |
| `LEFT_CTRL` | Left Ctrl | CtrlL | 212 |
| `LEFT_ALT` | Left Alt | AltL | 213 |
| `LEFT_SHIFT` | Left Shift | ShiftL | 217 |
| `RIGHT_ALT` | Right Alt | AltR | 214 |
| `RIGHT_CTRL` | Right Ctrl | CtrlR | 215 |
| `RIGHT_SHIFT` | Right Shift | ShiftR | 216 |
| `OSKEY` | OS Key | Cmd | 172 |
| `APP` | Application | App | 178 |
| `GRLESS` | Grless |  | 173 |
| `ESC` | Esc |  | 218 |
| `TAB` | Tab |  | 219 |
| `RET` | Return | Enter | 220 |
| `SPACE` | Space Bar | Spacebar | 221 |
| `LINE_FEED` | Line Feed |  | 222 |
| `BACK_SPACE` | Backspace | BkSpace | 223 |
| `DEL` | Delete | Del | 224 |
| `SEMI_COLON` | ; |  | 225 |
| `PERIOD` | . |  | 226 |
| `COMMA` | , |  | 227 |
| `QUOTE` | " |  | 228 |
| `ACCENT_GRAVE` | ` |  | 229 |
| `MINUS` | - |  | 230 |
| `PLUS` | + |  | 231 |
| `SLASH` | / |  | 232 |
| `BACK_SLASH` | \ |  | 233 |
| `EQUAL` | = |  | 234 |
| `LEFT_BRACKET` | [ |  | 235 |
| `RIGHT_BRACKET` | ] |  | 236 |
| `LEFT_ARROW` | Left Arrow | ← | 137 |
| `DOWN_ARROW` | Down Arrow | ↓ | 138 |
| `RIGHT_ARROW` | Right Arrow | → | 139 |
| `UP_ARROW` | Up Arrow | ↑ | 140 |
| `NUMPAD_2` | Numpad 2 | Pad2 | 152 |
| `NUMPAD_4` | Numpad 4 | Pad4 | 154 |
| `NUMPAD_6` | Numpad 6 | Pad6 | 156 |
| `NUMPAD_8` | Numpad 8 | Pad8 | 158 |
| `NUMPAD_1` | Numpad 1 | Pad1 | 151 |
| `NUMPAD_3` | Numpad 3 | Pad3 | 153 |
| `NUMPAD_5` | Numpad 5 | Pad5 | 155 |
| `NUMPAD_7` | Numpad 7 | Pad7 | 157 |
| `NUMPAD_9` | Numpad 9 | Pad9 | 159 |
| `NUMPAD_PERIOD` | Numpad . | Pad. | 199 |
| `NUMPAD_SLASH` | Numpad / | Pad/ | 161 |
| `NUMPAD_ASTERIX` | Numpad * | Pad* | 160 |
| `NUMPAD_0` | Numpad 0 | Pad0 | 150 |
| `NUMPAD_MINUS` | Numpad - | Pad- | 162 |
| `NUMPAD_ENTER` | Numpad Enter | PadEnter | 163 |
| `NUMPAD_PLUS` | Numpad + | Pad+ | 164 |
| `F1` | F1 |  | 300 |
| `F2` | F2 |  | 301 |
| `F3` | F3 |  | 302 |
| `F4` | F4 |  | 303 |
| `F5` | F5 |  | 304 |
| `F6` | F6 |  | 305 |
| `F7` | F7 |  | 306 |
| `F8` | F8 |  | 307 |
| `F9` | F9 |  | 308 |
| `F10` | F10 |  | 309 |
| `F11` | F11 |  | 310 |
| `F12` | F12 |  | 311 |
| `F13` | F13 |  | 312 |
| `F14` | F14 |  | 313 |
| `F15` | F15 |  | 314 |
| `F16` | F16 |  | 315 |
| `F17` | F17 |  | 316 |
| `F18` | F18 |  | 317 |
| `F19` | F19 |  | 318 |
| `F20` | F20 |  | 319 |
| `F21` | F21 |  | 320 |
| `F22` | F22 |  | 321 |
| `F23` | F23 |  | 322 |
| `F24` | F24 |  | 323 |
| `PAUSE` | Pause |  | 165 |
| `INSERT` | Insert | Ins | 166 |
| `HOME` | Home |  | 167 |
| `PAGE_UP` | Page Up | PgUp | 168 |
| `PAGE_DOWN` | Page Down | PgDown | 169 |
| `END` | End |  | 170 |
| `MEDIA_PLAY` | Media Play/Pause | ⏯ | 174 |
| `MEDIA_STOP` | Media Stop | ⏹ | 175 |
| `MEDIA_FIRST` | Media First | ⏮ | 176 |
| `MEDIA_LAST` | Media Last | ⏭ | 177 |
| `TEXTINPUT` | Text Input | TxtIn | -2 |
| `WINDOW_DEACTIVATE` | Window Deactivate |  | 260 |
| `TIMER` | Timer | Tmr | 272 |
| `TIMER0` | Timer 0 | Tmr0 | 273 |
| `TIMER1` | Timer 1 | Tmr1 | 274 |
| `TIMER2` | Timer 2 | Tmr2 | 275 |
| `TIMER_JOBS` | Timer Jobs | TmrJob | 276 |
| `TIMER_AUTOSAVE` | Timer Autosave | TmrSave | 277 |
| `TIMER_REPORT` | Timer Report | TmrReport | 278 |
| `TIMERREGION` | Timer Region | TmrReg | 279 |
| `NDOF_MOTION` | NDOF Motion | NdofMov | 400 |
| `NDOF_BUTTON_MENU` | NDOF Menu | NdofMenu | 401 |
| `NDOF_BUTTON_FIT` | NDOF Fit | NdofFit | 402 |
| `NDOF_BUTTON_TOP` | NDOF Top | Ndof↑ | 403 |
| `NDOF_BUTTON_BOTTOM` | NDOF Bottom | Ndof↓ | 404 |
| `NDOF_BUTTON_LEFT` | NDOF Left | Ndof← | 405 |
| `NDOF_BUTTON_RIGHT` | NDOF Right | Ndof→ | 406 |
| `NDOF_BUTTON_FRONT` | NDOF Front | NdofFront | 407 |
| `NDOF_BUTTON_BACK` | NDOF Back | NdofBack | 408 |
| `NDOF_BUTTON_ISO1` | NDOF Isometric 1 | NdofIso1 | 409 |
| `NDOF_BUTTON_ISO2` | NDOF Isometric 2 | NdofIso2 | 410 |
| `NDOF_BUTTON_ROLL_CW` | NDOF Roll CW | NdofRCW | 411 |
| `NDOF_BUTTON_ROLL_CCW` | NDOF Roll CCW | NdofRCCW | 412 |
| `NDOF_BUTTON_SPIN_CW` | NDOF Spin CW | NdofSCW | 413 |
| `NDOF_BUTTON_SPIN_CCW` | NDOF Spin CCW | NdofSCCW | 414 |
| `NDOF_BUTTON_TILT_CW` | NDOF Tilt CW | NdofTCW | 415 |
| `NDOF_BUTTON_TILT_CCW` | NDOF Tilt CCW | NdofTCCW | 416 |
| `NDOF_BUTTON_ROTATE` | NDOF Rotate | NdofRot | 417 |
| `NDOF_BUTTON_PANZOOM` | NDOF Pan/Zoom | NdofPanZoom | 418 |
| `NDOF_BUTTON_DOMINANT` | NDOF Dominant | NdofDom | 419 |
| `NDOF_BUTTON_PLUS` | NDOF Plus | Ndof+ | 420 |
| `NDOF_BUTTON_MINUS` | NDOF Minus | Ndof- | 421 |
| `NDOF_BUTTON_V1` | NDOF View 1 | NdofView1 | 422 |
| `NDOF_BUTTON_V2` | NDOF View 2 | NdofView2 | 423 |
| `NDOF_BUTTON_V3` | NDOF View 3 | NdofView3 | 424 |
| `NDOF_BUTTON_SAVE_V1` | NDOF Save View 1 | NdofSaveView1 | 446 |
| `NDOF_BUTTON_SAVE_V2` | NDOF Save View 2 | NdofSaveView2 | 447 |
| `NDOF_BUTTON_SAVE_V3` | NDOF Save View 3 | NdofSaveView3 | 448 |
| `NDOF_BUTTON_1` | NDOF Button 1 | NdofB1 | 426 |
| `NDOF_BUTTON_2` | NDOF Button 2 | NdofB2 | 427 |
| `NDOF_BUTTON_3` | NDOF Button 3 | NdofB3 | 428 |
| `NDOF_BUTTON_4` | NDOF Button 4 | NdofB4 | 429 |
| `NDOF_BUTTON_5` | NDOF Button 5 | NdofB5 | 430 |
| `NDOF_BUTTON_6` | NDOF Button 6 | NdofB6 | 431 |
| `NDOF_BUTTON_7` | NDOF Button 7 | NdofB7 | 432 |
| `NDOF_BUTTON_8` | NDOF Button 8 | NdofB8 | 433 |
| `NDOF_BUTTON_9` | NDOF Button 9 | NdofB9 | 434 |
| `NDOF_BUTTON_10` | NDOF Button 10 | NdofB10 | 435 |
| `NDOF_BUTTON_11` | NDOF Button 11 | NdofB11 | 436 |
| `NDOF_BUTTON_12` | NDOF Button 12 | NdofB12 | 437 |
| `ACTIONZONE_AREA` | ActionZone Area | AZone Area | 20480 |
| `ACTIONZONE_REGION` | ActionZone Region | AZone Region | 20481 |
| `ACTIONZONE_FULLSCREEN` | ActionZone Fullscreen | AZone FullScr | 20497 |
| `XR_ACTION` | XR Action |  | 20528 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter direction

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"ANY"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ANY` | Any |  | -1 |
| `NORTH` | North |  | 1 |
| `NORTH_EAST` | North-East |  | 2 |
| `EAST` | East |  | 3 |
| `SOUTH_EAST` | South-East |  | 4 |
| `SOUTH` | South |  | 5 |
| `SOUTH_WEST` | South-West |  | 6 |
| `WEST` | West |  | 7 |
| `NORTH_WEST` | North-West |  | 8 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter repeat

When set, accept key-repeat events

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

#### parameter head

Force item to be added at start (not end) of key map so that it doesn't get blocked by an existing key map item

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

#### parameter item

Added key map item

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyMapItem](KeyMapItem.md)

### function new_modal

new_modal

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter propvalue

_No description is exposed for this field in this RNA snapshot._

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

#### parameter type

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` |  |  | 0 |
| `LEFTMOUSE` | Left Mouse | LMB | 1 |
| `MIDDLEMOUSE` | Middle Mouse | MMB | 2 |
| `RIGHTMOUSE` | Right Mouse | RMB | 3 |
| `BUTTON4MOUSE` | Button4 Mouse | MB4 | 7 |
| `BUTTON5MOUSE` | Button5 Mouse | MB5 | 8 |
| `BUTTON6MOUSE` | Button6 Mouse | MB6 | 18 |
| `BUTTON7MOUSE` | Button7 Mouse | MB7 | 19 |
| `PEN` | Pen |  | 26 |
| `ERASER` | Eraser |  | 27 |
| `MOUSEMOVE` | Mouse Move | MsMov | 4 |
| `INBETWEEN_MOUSEMOVE` | In-between Move | MsSubMov | 17 |
| `TRACKPADPAN` | Mouse/Trackpad Pan | MsPan | 14 |
| `TRACKPADZOOM` | Mouse/Trackpad Zoom | MsZoom | 15 |
| `MOUSEROTATE` | Mouse/Trackpad Rotate | MsRot | 16 |
| `MOUSESMARTZOOM` | Mouse/Trackpad Smart Zoom | MsSmartZoom | 23 |
| `WHEELUPMOUSE` | Wheel Up | WhUp | 10 |
| `WHEELDOWNMOUSE` | Wheel Down | WhDown | 11 |
| `WHEELINMOUSE` | Wheel In | WhIn | 12 |
| `WHEELOUTMOUSE` | Wheel Out | WhOut | 13 |
| `A` | A |  | 97 |
| `B` | B |  | 98 |
| `C` | C |  | 99 |
| `D` | D |  | 100 |
| `E` | E |  | 101 |
| `F` | F |  | 102 |
| `G` | G |  | 103 |
| `H` | H |  | 104 |
| `I` | I |  | 105 |
| `J` | J |  | 106 |
| `K` | K |  | 107 |
| `L` | L |  | 108 |
| `M` | M |  | 109 |
| `N` | N |  | 110 |
| `O` | O |  | 111 |
| `P` | P |  | 112 |
| `Q` | Q |  | 113 |
| `R` | R |  | 114 |
| `S` | S |  | 115 |
| `T` | T |  | 116 |
| `U` | U |  | 117 |
| `V` | V |  | 118 |
| `W` | W |  | 119 |
| `X` | X |  | 120 |
| `Y` | Y |  | 121 |
| `Z` | Z |  | 122 |
| `ZERO` | 0 |  | 48 |
| `ONE` | 1 |  | 49 |
| `TWO` | 2 |  | 50 |
| `THREE` | 3 |  | 51 |
| `FOUR` | 4 |  | 52 |
| `FIVE` | 5 |  | 53 |
| `SIX` | 6 |  | 54 |
| `SEVEN` | 7 |  | 55 |
| `EIGHT` | 8 |  | 56 |
| `NINE` | 9 |  | 57 |
| `LEFT_CTRL` | Left Ctrl | CtrlL | 212 |
| `LEFT_ALT` | Left Alt | AltL | 213 |
| `LEFT_SHIFT` | Left Shift | ShiftL | 217 |
| `RIGHT_ALT` | Right Alt | AltR | 214 |
| `RIGHT_CTRL` | Right Ctrl | CtrlR | 215 |
| `RIGHT_SHIFT` | Right Shift | ShiftR | 216 |
| `OSKEY` | OS Key | Cmd | 172 |
| `APP` | Application | App | 178 |
| `GRLESS` | Grless |  | 173 |
| `ESC` | Esc |  | 218 |
| `TAB` | Tab |  | 219 |
| `RET` | Return | Enter | 220 |
| `SPACE` | Space Bar | Spacebar | 221 |
| `LINE_FEED` | Line Feed |  | 222 |
| `BACK_SPACE` | Backspace | BkSpace | 223 |
| `DEL` | Delete | Del | 224 |
| `SEMI_COLON` | ; |  | 225 |
| `PERIOD` | . |  | 226 |
| `COMMA` | , |  | 227 |
| `QUOTE` | " |  | 228 |
| `ACCENT_GRAVE` | ` |  | 229 |
| `MINUS` | - |  | 230 |
| `PLUS` | + |  | 231 |
| `SLASH` | / |  | 232 |
| `BACK_SLASH` | \ |  | 233 |
| `EQUAL` | = |  | 234 |
| `LEFT_BRACKET` | [ |  | 235 |
| `RIGHT_BRACKET` | ] |  | 236 |
| `LEFT_ARROW` | Left Arrow | ← | 137 |
| `DOWN_ARROW` | Down Arrow | ↓ | 138 |
| `RIGHT_ARROW` | Right Arrow | → | 139 |
| `UP_ARROW` | Up Arrow | ↑ | 140 |
| `NUMPAD_2` | Numpad 2 | Pad2 | 152 |
| `NUMPAD_4` | Numpad 4 | Pad4 | 154 |
| `NUMPAD_6` | Numpad 6 | Pad6 | 156 |
| `NUMPAD_8` | Numpad 8 | Pad8 | 158 |
| `NUMPAD_1` | Numpad 1 | Pad1 | 151 |
| `NUMPAD_3` | Numpad 3 | Pad3 | 153 |
| `NUMPAD_5` | Numpad 5 | Pad5 | 155 |
| `NUMPAD_7` | Numpad 7 | Pad7 | 157 |
| `NUMPAD_9` | Numpad 9 | Pad9 | 159 |
| `NUMPAD_PERIOD` | Numpad . | Pad. | 199 |
| `NUMPAD_SLASH` | Numpad / | Pad/ | 161 |
| `NUMPAD_ASTERIX` | Numpad * | Pad* | 160 |
| `NUMPAD_0` | Numpad 0 | Pad0 | 150 |
| `NUMPAD_MINUS` | Numpad - | Pad- | 162 |
| `NUMPAD_ENTER` | Numpad Enter | PadEnter | 163 |
| `NUMPAD_PLUS` | Numpad + | Pad+ | 164 |
| `F1` | F1 |  | 300 |
| `F2` | F2 |  | 301 |
| `F3` | F3 |  | 302 |
| `F4` | F4 |  | 303 |
| `F5` | F5 |  | 304 |
| `F6` | F6 |  | 305 |
| `F7` | F7 |  | 306 |
| `F8` | F8 |  | 307 |
| `F9` | F9 |  | 308 |
| `F10` | F10 |  | 309 |
| `F11` | F11 |  | 310 |
| `F12` | F12 |  | 311 |
| `F13` | F13 |  | 312 |
| `F14` | F14 |  | 313 |
| `F15` | F15 |  | 314 |
| `F16` | F16 |  | 315 |
| `F17` | F17 |  | 316 |
| `F18` | F18 |  | 317 |
| `F19` | F19 |  | 318 |
| `F20` | F20 |  | 319 |
| `F21` | F21 |  | 320 |
| `F22` | F22 |  | 321 |
| `F23` | F23 |  | 322 |
| `F24` | F24 |  | 323 |
| `PAUSE` | Pause |  | 165 |
| `INSERT` | Insert | Ins | 166 |
| `HOME` | Home |  | 167 |
| `PAGE_UP` | Page Up | PgUp | 168 |
| `PAGE_DOWN` | Page Down | PgDown | 169 |
| `END` | End |  | 170 |
| `MEDIA_PLAY` | Media Play/Pause | ⏯ | 174 |
| `MEDIA_STOP` | Media Stop | ⏹ | 175 |
| `MEDIA_FIRST` | Media First | ⏮ | 176 |
| `MEDIA_LAST` | Media Last | ⏭ | 177 |
| `TEXTINPUT` | Text Input | TxtIn | -2 |
| `WINDOW_DEACTIVATE` | Window Deactivate |  | 260 |
| `TIMER` | Timer | Tmr | 272 |
| `TIMER0` | Timer 0 | Tmr0 | 273 |
| `TIMER1` | Timer 1 | Tmr1 | 274 |
| `TIMER2` | Timer 2 | Tmr2 | 275 |
| `TIMER_JOBS` | Timer Jobs | TmrJob | 276 |
| `TIMER_AUTOSAVE` | Timer Autosave | TmrSave | 277 |
| `TIMER_REPORT` | Timer Report | TmrReport | 278 |
| `TIMERREGION` | Timer Region | TmrReg | 279 |
| `NDOF_MOTION` | NDOF Motion | NdofMov | 400 |
| `NDOF_BUTTON_MENU` | NDOF Menu | NdofMenu | 401 |
| `NDOF_BUTTON_FIT` | NDOF Fit | NdofFit | 402 |
| `NDOF_BUTTON_TOP` | NDOF Top | Ndof↑ | 403 |
| `NDOF_BUTTON_BOTTOM` | NDOF Bottom | Ndof↓ | 404 |
| `NDOF_BUTTON_LEFT` | NDOF Left | Ndof← | 405 |
| `NDOF_BUTTON_RIGHT` | NDOF Right | Ndof→ | 406 |
| `NDOF_BUTTON_FRONT` | NDOF Front | NdofFront | 407 |
| `NDOF_BUTTON_BACK` | NDOF Back | NdofBack | 408 |
| `NDOF_BUTTON_ISO1` | NDOF Isometric 1 | NdofIso1 | 409 |
| `NDOF_BUTTON_ISO2` | NDOF Isometric 2 | NdofIso2 | 410 |
| `NDOF_BUTTON_ROLL_CW` | NDOF Roll CW | NdofRCW | 411 |
| `NDOF_BUTTON_ROLL_CCW` | NDOF Roll CCW | NdofRCCW | 412 |
| `NDOF_BUTTON_SPIN_CW` | NDOF Spin CW | NdofSCW | 413 |
| `NDOF_BUTTON_SPIN_CCW` | NDOF Spin CCW | NdofSCCW | 414 |
| `NDOF_BUTTON_TILT_CW` | NDOF Tilt CW | NdofTCW | 415 |
| `NDOF_BUTTON_TILT_CCW` | NDOF Tilt CCW | NdofTCCW | 416 |
| `NDOF_BUTTON_ROTATE` | NDOF Rotate | NdofRot | 417 |
| `NDOF_BUTTON_PANZOOM` | NDOF Pan/Zoom | NdofPanZoom | 418 |
| `NDOF_BUTTON_DOMINANT` | NDOF Dominant | NdofDom | 419 |
| `NDOF_BUTTON_PLUS` | NDOF Plus | Ndof+ | 420 |
| `NDOF_BUTTON_MINUS` | NDOF Minus | Ndof- | 421 |
| `NDOF_BUTTON_V1` | NDOF View 1 | NdofView1 | 422 |
| `NDOF_BUTTON_V2` | NDOF View 2 | NdofView2 | 423 |
| `NDOF_BUTTON_V3` | NDOF View 3 | NdofView3 | 424 |
| `NDOF_BUTTON_SAVE_V1` | NDOF Save View 1 | NdofSaveView1 | 446 |
| `NDOF_BUTTON_SAVE_V2` | NDOF Save View 2 | NdofSaveView2 | 447 |
| `NDOF_BUTTON_SAVE_V3` | NDOF Save View 3 | NdofSaveView3 | 448 |
| `NDOF_BUTTON_1` | NDOF Button 1 | NdofB1 | 426 |
| `NDOF_BUTTON_2` | NDOF Button 2 | NdofB2 | 427 |
| `NDOF_BUTTON_3` | NDOF Button 3 | NdofB3 | 428 |
| `NDOF_BUTTON_4` | NDOF Button 4 | NdofB4 | 429 |
| `NDOF_BUTTON_5` | NDOF Button 5 | NdofB5 | 430 |
| `NDOF_BUTTON_6` | NDOF Button 6 | NdofB6 | 431 |
| `NDOF_BUTTON_7` | NDOF Button 7 | NdofB7 | 432 |
| `NDOF_BUTTON_8` | NDOF Button 8 | NdofB8 | 433 |
| `NDOF_BUTTON_9` | NDOF Button 9 | NdofB9 | 434 |
| `NDOF_BUTTON_10` | NDOF Button 10 | NdofB10 | 435 |
| `NDOF_BUTTON_11` | NDOF Button 11 | NdofB11 | 436 |
| `NDOF_BUTTON_12` | NDOF Button 12 | NdofB12 | 437 |
| `ACTIONZONE_AREA` | ActionZone Area | AZone Area | 20480 |
| `ACTIONZONE_REGION` | ActionZone Region | AZone Region | 20481 |
| `ACTIONZONE_FULLSCREEN` | ActionZone Fullscreen | AZone FullScr | 20497 |
| `XR_ACTION` | XR Action |  | 20528 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter value

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NOTHING"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ANY` | Any |  | -1 |
| `PRESS` | Press |  | 1 |
| `RELEASE` | Release |  | 2 |
| `CLICK` | Click |  | 3 |
| `DOUBLE_CLICK` | Double Click |  | 4 |
| `CLICK_DRAG` | Click Drag |  | 5 |
| `NOTHING` | Nothing |  | 0 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter any

_No description is exposed for this field in this RNA snapshot._

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

#### parameter shift

_No description is exposed for this field in this RNA snapshot._

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1`
- `hard_max`: `1`
- `soft_min`: `-1`
- `soft_max`: `1`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter ctrl

_No description is exposed for this field in this RNA snapshot._

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1`
- `hard_max`: `1`
- `soft_min`: `-1`
- `soft_max`: `1`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter alt

_No description is exposed for this field in this RNA snapshot._

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1`
- `hard_max`: `1`
- `soft_min`: `-1`
- `soft_max`: `1`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter oskey

_No description is exposed for this field in this RNA snapshot._

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-1`
- `hard_max`: `1`
- `soft_min`: `-1`
- `soft_max`: `1`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter key_modifier

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` |  |  | 0 |
| `LEFTMOUSE` | Left Mouse | LMB | 1 |
| `MIDDLEMOUSE` | Middle Mouse | MMB | 2 |
| `RIGHTMOUSE` | Right Mouse | RMB | 3 |
| `BUTTON4MOUSE` | Button4 Mouse | MB4 | 7 |
| `BUTTON5MOUSE` | Button5 Mouse | MB5 | 8 |
| `BUTTON6MOUSE` | Button6 Mouse | MB6 | 18 |
| `BUTTON7MOUSE` | Button7 Mouse | MB7 | 19 |
| `PEN` | Pen |  | 26 |
| `ERASER` | Eraser |  | 27 |
| `MOUSEMOVE` | Mouse Move | MsMov | 4 |
| `INBETWEEN_MOUSEMOVE` | In-between Move | MsSubMov | 17 |
| `TRACKPADPAN` | Mouse/Trackpad Pan | MsPan | 14 |
| `TRACKPADZOOM` | Mouse/Trackpad Zoom | MsZoom | 15 |
| `MOUSEROTATE` | Mouse/Trackpad Rotate | MsRot | 16 |
| `MOUSESMARTZOOM` | Mouse/Trackpad Smart Zoom | MsSmartZoom | 23 |
| `WHEELUPMOUSE` | Wheel Up | WhUp | 10 |
| `WHEELDOWNMOUSE` | Wheel Down | WhDown | 11 |
| `WHEELINMOUSE` | Wheel In | WhIn | 12 |
| `WHEELOUTMOUSE` | Wheel Out | WhOut | 13 |
| `A` | A |  | 97 |
| `B` | B |  | 98 |
| `C` | C |  | 99 |
| `D` | D |  | 100 |
| `E` | E |  | 101 |
| `F` | F |  | 102 |
| `G` | G |  | 103 |
| `H` | H |  | 104 |
| `I` | I |  | 105 |
| `J` | J |  | 106 |
| `K` | K |  | 107 |
| `L` | L |  | 108 |
| `M` | M |  | 109 |
| `N` | N |  | 110 |
| `O` | O |  | 111 |
| `P` | P |  | 112 |
| `Q` | Q |  | 113 |
| `R` | R |  | 114 |
| `S` | S |  | 115 |
| `T` | T |  | 116 |
| `U` | U |  | 117 |
| `V` | V |  | 118 |
| `W` | W |  | 119 |
| `X` | X |  | 120 |
| `Y` | Y |  | 121 |
| `Z` | Z |  | 122 |
| `ZERO` | 0 |  | 48 |
| `ONE` | 1 |  | 49 |
| `TWO` | 2 |  | 50 |
| `THREE` | 3 |  | 51 |
| `FOUR` | 4 |  | 52 |
| `FIVE` | 5 |  | 53 |
| `SIX` | 6 |  | 54 |
| `SEVEN` | 7 |  | 55 |
| `EIGHT` | 8 |  | 56 |
| `NINE` | 9 |  | 57 |
| `LEFT_CTRL` | Left Ctrl | CtrlL | 212 |
| `LEFT_ALT` | Left Alt | AltL | 213 |
| `LEFT_SHIFT` | Left Shift | ShiftL | 217 |
| `RIGHT_ALT` | Right Alt | AltR | 214 |
| `RIGHT_CTRL` | Right Ctrl | CtrlR | 215 |
| `RIGHT_SHIFT` | Right Shift | ShiftR | 216 |
| `OSKEY` | OS Key | Cmd | 172 |
| `APP` | Application | App | 178 |
| `GRLESS` | Grless |  | 173 |
| `ESC` | Esc |  | 218 |
| `TAB` | Tab |  | 219 |
| `RET` | Return | Enter | 220 |
| `SPACE` | Space Bar | Spacebar | 221 |
| `LINE_FEED` | Line Feed |  | 222 |
| `BACK_SPACE` | Backspace | BkSpace | 223 |
| `DEL` | Delete | Del | 224 |
| `SEMI_COLON` | ; |  | 225 |
| `PERIOD` | . |  | 226 |
| `COMMA` | , |  | 227 |
| `QUOTE` | " |  | 228 |
| `ACCENT_GRAVE` | ` |  | 229 |
| `MINUS` | - |  | 230 |
| `PLUS` | + |  | 231 |
| `SLASH` | / |  | 232 |
| `BACK_SLASH` | \ |  | 233 |
| `EQUAL` | = |  | 234 |
| `LEFT_BRACKET` | [ |  | 235 |
| `RIGHT_BRACKET` | ] |  | 236 |
| `LEFT_ARROW` | Left Arrow | ← | 137 |
| `DOWN_ARROW` | Down Arrow | ↓ | 138 |
| `RIGHT_ARROW` | Right Arrow | → | 139 |
| `UP_ARROW` | Up Arrow | ↑ | 140 |
| `NUMPAD_2` | Numpad 2 | Pad2 | 152 |
| `NUMPAD_4` | Numpad 4 | Pad4 | 154 |
| `NUMPAD_6` | Numpad 6 | Pad6 | 156 |
| `NUMPAD_8` | Numpad 8 | Pad8 | 158 |
| `NUMPAD_1` | Numpad 1 | Pad1 | 151 |
| `NUMPAD_3` | Numpad 3 | Pad3 | 153 |
| `NUMPAD_5` | Numpad 5 | Pad5 | 155 |
| `NUMPAD_7` | Numpad 7 | Pad7 | 157 |
| `NUMPAD_9` | Numpad 9 | Pad9 | 159 |
| `NUMPAD_PERIOD` | Numpad . | Pad. | 199 |
| `NUMPAD_SLASH` | Numpad / | Pad/ | 161 |
| `NUMPAD_ASTERIX` | Numpad * | Pad* | 160 |
| `NUMPAD_0` | Numpad 0 | Pad0 | 150 |
| `NUMPAD_MINUS` | Numpad - | Pad- | 162 |
| `NUMPAD_ENTER` | Numpad Enter | PadEnter | 163 |
| `NUMPAD_PLUS` | Numpad + | Pad+ | 164 |
| `F1` | F1 |  | 300 |
| `F2` | F2 |  | 301 |
| `F3` | F3 |  | 302 |
| `F4` | F4 |  | 303 |
| `F5` | F5 |  | 304 |
| `F6` | F6 |  | 305 |
| `F7` | F7 |  | 306 |
| `F8` | F8 |  | 307 |
| `F9` | F9 |  | 308 |
| `F10` | F10 |  | 309 |
| `F11` | F11 |  | 310 |
| `F12` | F12 |  | 311 |
| `F13` | F13 |  | 312 |
| `F14` | F14 |  | 313 |
| `F15` | F15 |  | 314 |
| `F16` | F16 |  | 315 |
| `F17` | F17 |  | 316 |
| `F18` | F18 |  | 317 |
| `F19` | F19 |  | 318 |
| `F20` | F20 |  | 319 |
| `F21` | F21 |  | 320 |
| `F22` | F22 |  | 321 |
| `F23` | F23 |  | 322 |
| `F24` | F24 |  | 323 |
| `PAUSE` | Pause |  | 165 |
| `INSERT` | Insert | Ins | 166 |
| `HOME` | Home |  | 167 |
| `PAGE_UP` | Page Up | PgUp | 168 |
| `PAGE_DOWN` | Page Down | PgDown | 169 |
| `END` | End |  | 170 |
| `MEDIA_PLAY` | Media Play/Pause | ⏯ | 174 |
| `MEDIA_STOP` | Media Stop | ⏹ | 175 |
| `MEDIA_FIRST` | Media First | ⏮ | 176 |
| `MEDIA_LAST` | Media Last | ⏭ | 177 |
| `TEXTINPUT` | Text Input | TxtIn | -2 |
| `WINDOW_DEACTIVATE` | Window Deactivate |  | 260 |
| `TIMER` | Timer | Tmr | 272 |
| `TIMER0` | Timer 0 | Tmr0 | 273 |
| `TIMER1` | Timer 1 | Tmr1 | 274 |
| `TIMER2` | Timer 2 | Tmr2 | 275 |
| `TIMER_JOBS` | Timer Jobs | TmrJob | 276 |
| `TIMER_AUTOSAVE` | Timer Autosave | TmrSave | 277 |
| `TIMER_REPORT` | Timer Report | TmrReport | 278 |
| `TIMERREGION` | Timer Region | TmrReg | 279 |
| `NDOF_MOTION` | NDOF Motion | NdofMov | 400 |
| `NDOF_BUTTON_MENU` | NDOF Menu | NdofMenu | 401 |
| `NDOF_BUTTON_FIT` | NDOF Fit | NdofFit | 402 |
| `NDOF_BUTTON_TOP` | NDOF Top | Ndof↑ | 403 |
| `NDOF_BUTTON_BOTTOM` | NDOF Bottom | Ndof↓ | 404 |
| `NDOF_BUTTON_LEFT` | NDOF Left | Ndof← | 405 |
| `NDOF_BUTTON_RIGHT` | NDOF Right | Ndof→ | 406 |
| `NDOF_BUTTON_FRONT` | NDOF Front | NdofFront | 407 |
| `NDOF_BUTTON_BACK` | NDOF Back | NdofBack | 408 |
| `NDOF_BUTTON_ISO1` | NDOF Isometric 1 | NdofIso1 | 409 |
| `NDOF_BUTTON_ISO2` | NDOF Isometric 2 | NdofIso2 | 410 |
| `NDOF_BUTTON_ROLL_CW` | NDOF Roll CW | NdofRCW | 411 |
| `NDOF_BUTTON_ROLL_CCW` | NDOF Roll CCW | NdofRCCW | 412 |
| `NDOF_BUTTON_SPIN_CW` | NDOF Spin CW | NdofSCW | 413 |
| `NDOF_BUTTON_SPIN_CCW` | NDOF Spin CCW | NdofSCCW | 414 |
| `NDOF_BUTTON_TILT_CW` | NDOF Tilt CW | NdofTCW | 415 |
| `NDOF_BUTTON_TILT_CCW` | NDOF Tilt CCW | NdofTCCW | 416 |
| `NDOF_BUTTON_ROTATE` | NDOF Rotate | NdofRot | 417 |
| `NDOF_BUTTON_PANZOOM` | NDOF Pan/Zoom | NdofPanZoom | 418 |
| `NDOF_BUTTON_DOMINANT` | NDOF Dominant | NdofDom | 419 |
| `NDOF_BUTTON_PLUS` | NDOF Plus | Ndof+ | 420 |
| `NDOF_BUTTON_MINUS` | NDOF Minus | Ndof- | 421 |
| `NDOF_BUTTON_V1` | NDOF View 1 | NdofView1 | 422 |
| `NDOF_BUTTON_V2` | NDOF View 2 | NdofView2 | 423 |
| `NDOF_BUTTON_V3` | NDOF View 3 | NdofView3 | 424 |
| `NDOF_BUTTON_SAVE_V1` | NDOF Save View 1 | NdofSaveView1 | 446 |
| `NDOF_BUTTON_SAVE_V2` | NDOF Save View 2 | NdofSaveView2 | 447 |
| `NDOF_BUTTON_SAVE_V3` | NDOF Save View 3 | NdofSaveView3 | 448 |
| `NDOF_BUTTON_1` | NDOF Button 1 | NdofB1 | 426 |
| `NDOF_BUTTON_2` | NDOF Button 2 | NdofB2 | 427 |
| `NDOF_BUTTON_3` | NDOF Button 3 | NdofB3 | 428 |
| `NDOF_BUTTON_4` | NDOF Button 4 | NdofB4 | 429 |
| `NDOF_BUTTON_5` | NDOF Button 5 | NdofB5 | 430 |
| `NDOF_BUTTON_6` | NDOF Button 6 | NdofB6 | 431 |
| `NDOF_BUTTON_7` | NDOF Button 7 | NdofB7 | 432 |
| `NDOF_BUTTON_8` | NDOF Button 8 | NdofB8 | 433 |
| `NDOF_BUTTON_9` | NDOF Button 9 | NdofB9 | 434 |
| `NDOF_BUTTON_10` | NDOF Button 10 | NdofB10 | 435 |
| `NDOF_BUTTON_11` | NDOF Button 11 | NdofB11 | 436 |
| `NDOF_BUTTON_12` | NDOF Button 12 | NdofB12 | 437 |
| `ACTIONZONE_AREA` | ActionZone Area | AZone Area | 20480 |
| `ACTIONZONE_REGION` | ActionZone Region | AZone Region | 20481 |
| `ACTIONZONE_FULLSCREEN` | ActionZone Fullscreen | AZone FullScr | 20497 |
| `XR_ACTION` | XR Action |  | 20528 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter direction

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"ANY"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `ANY` | Any |  | -1 |
| `NORTH` | North |  | 1 |
| `NORTH_EAST` | North-East |  | 2 |
| `EAST` | East |  | 3 |
| `SOUTH_EAST` | South-East |  | 4 |
| `SOUTH` | South |  | 5 |
| `SOUTH_WEST` | South-West |  | 6 |
| `WEST` | West |  | 7 |
| `NORTH_WEST` | North-West |  | 8 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter repeat

When set, accept key-repeat events

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

#### parameter item

Added key map item

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyMapItem](KeyMapItem.md)

### function new_from_item

new_from_item

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter item

Item to use as a reference

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyMapItem](KeyMapItem.md)

#### parameter head

_No description is exposed for this field in this RNA snapshot._

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

#### parameter result

Added key map item

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyMapItem](KeyMapItem.md)

### function remove

remove

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter item

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyMapItem](KeyMapItem.md)

### function from_id

from_id

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter id

ID of the item

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `-10000`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

#### parameter item

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyMapItem](KeyMapItem.md)

### function find_from_operator

find_from_operator

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter idname

_No description is exposed for this field in this RNA snapshot._

- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `""`

#### parameter properties

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [OperatorProperties](https://docs.blender.org/api/4.4/bpy.types.OperatorProperties.html) (not archived as a standalone type)

#### parameter include

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `["ACTIONZONE", "KEYBOARD", "MOUSE", "NDOF"]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `KEYBOARD_MODIFIER` | Keyboard Modifier |  | 1 |
| `KEYBOARD` | Keyboard |  | 2 |
| `MOUSE_WHEEL` | Mouse Wheel |  | 4 |
| `MOUSE_GESTURE` | Mouse Gesture |  | 8 |
| `MOUSE_BUTTON` | Mouse Button |  | 16 |
| `MOUSE` | Mouse |  | 32 |
| `NDOF` | NDOF |  | 64 |
| `ACTIONZONE` | Action Zone |  | 128 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter exclude

_No description is exposed for this field in this RNA snapshot._

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `true`
- `is_animatable`: `true`
- `default_flag`: `[]`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `KEYBOARD_MODIFIER` | Keyboard Modifier |  | 1 |
| `KEYBOARD` | Keyboard |  | 2 |
| `MOUSE_WHEEL` | Mouse Wheel |  | 4 |
| `MOUSE_GESTURE` | Mouse Gesture |  | 8 |
| `MOUSE_BUTTON` | Mouse Button |  | 16 |
| `MOUSE` | Mouse |  | 32 |
| `NDOF` | NDOF |  | 64 |
| `ACTIONZONE` | Action Zone |  | 128 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

#### parameter item

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyMapItem](KeyMapItem.md)

### function match_event

match_event

RNA flags: `use_self=true`, `use_self_type=false`, `is_registered=false`, `is_registered_optional=false`.

Parameters are listed in RNA order. Output-marked parameters represent results. This is structured metadata, not a synthesized callable Python signature.

#### parameter event

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Event](Event.md)

#### parameter item

_No description is exposed for this field in this RNA snapshot._

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [KeyMapItem](KeyMapItem.md)

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [KeyMap](KeyMap.md) — property container/interface `keymap_items`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of KeyMapItems](../../../Capability%20Library/Blender%20Members/Types/KeyMapItems/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
