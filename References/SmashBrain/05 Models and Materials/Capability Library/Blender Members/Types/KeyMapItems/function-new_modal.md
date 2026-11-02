---
title: "bpy.types.KeyMapItems.new_modal (function)"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
member_kind: "function"
symbol_key: "KeyMapItems:function:new_modal"
source_snapshot_sha256: "944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158"
source_record_sha256: "108131624abb05e0c263598fed76e9b283801760645525397e4c2a80c38688b3"
source_json_path: "types.KeyMapItems.own_functions[1]"
---

# bpy.types.KeyMapItems.new\_modal (function)

Related: [Own-member index](INDEX.md) · [Existing type reference](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyMapItems.md) · [Subject](../../Subjects/Interface%20Editors%20and%20Input.md) · [Method and evidence limits](../../METHOD.md) · [License](../../LICENSE-AND-PROVENANCE.md)

Imported Blender 4.4.3 RNA metadata; behavior remains unreviewed. No example, export or runtime operation was executed for this card.

## Source description

> new\_modal

## Function metadata

- `identifier`: `"new_modal"`
- `use_self`: `true`
- `use_self_type`: `false`
- `is_registered`: `false`
- `is_registered_optional`: `false`

## Parameters in recorded order

### 1. propvalue — input

- `identifier`: `"propvalue"`
- `name`: `"Property Value"`
- `type`: `"STRING"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `""`

### 2. type — input

- `identifier`: `"type"`
- `name`: `"Type"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"NONE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| NONE |  |  | 0 |
| LEFTMOUSE | Left Mouse | LMB | 1 |
| MIDDLEMOUSE | Middle Mouse | MMB | 2 |
| RIGHTMOUSE | Right Mouse | RMB | 3 |
| BUTTON4MOUSE | Button4 Mouse | MB4 | 7 |
| BUTTON5MOUSE | Button5 Mouse | MB5 | 8 |
| BUTTON6MOUSE | Button6 Mouse | MB6 | 18 |
| BUTTON7MOUSE | Button7 Mouse | MB7 | 19 |
| PEN | Pen |  | 26 |
| ERASER | Eraser |  | 27 |
| MOUSEMOVE | Mouse Move | MsMov | 4 |
| INBETWEEN\_MOUSEMOVE | In-between Move | MsSubMov | 17 |
| TRACKPADPAN | Mouse/Trackpad Pan | MsPan | 14 |
| TRACKPADZOOM | Mouse/Trackpad Zoom | MsZoom | 15 |
| MOUSEROTATE | Mouse/Trackpad Rotate | MsRot | 16 |
| MOUSESMARTZOOM | Mouse/Trackpad Smart Zoom | MsSmartZoom | 23 |
| WHEELUPMOUSE | Wheel Up | WhUp | 10 |
| WHEELDOWNMOUSE | Wheel Down | WhDown | 11 |
| WHEELINMOUSE | Wheel In | WhIn | 12 |
| WHEELOUTMOUSE | Wheel Out | WhOut | 13 |
| A | A |  | 97 |
| B | B |  | 98 |
| C | C |  | 99 |
| D | D |  | 100 |
| E | E |  | 101 |
| F | F |  | 102 |
| G | G |  | 103 |
| H | H |  | 104 |
| I | I |  | 105 |
| J | J |  | 106 |
| K | K |  | 107 |
| L | L |  | 108 |
| M | M |  | 109 |
| N | N |  | 110 |
| O | O |  | 111 |
| P | P |  | 112 |
| Q | Q |  | 113 |
| R | R |  | 114 |
| S | S |  | 115 |
| T | T |  | 116 |
| U | U |  | 117 |
| V | V |  | 118 |
| W | W |  | 119 |
| X | X |  | 120 |
| Y | Y |  | 121 |
| Z | Z |  | 122 |
| ZERO | 0 |  | 48 |
| ONE | 1 |  | 49 |
| TWO | 2 |  | 50 |
| THREE | 3 |  | 51 |
| FOUR | 4 |  | 52 |
| FIVE | 5 |  | 53 |
| SIX | 6 |  | 54 |
| SEVEN | 7 |  | 55 |
| EIGHT | 8 |  | 56 |
| NINE | 9 |  | 57 |
| LEFT\_CTRL | Left Ctrl | CtrlL | 212 |
| LEFT\_ALT | Left Alt | AltL | 213 |
| LEFT\_SHIFT | Left Shift | ShiftL | 217 |
| RIGHT\_ALT | Right Alt | AltR | 214 |
| RIGHT\_CTRL | Right Ctrl | CtrlR | 215 |
| RIGHT\_SHIFT | Right Shift | ShiftR | 216 |
| OSKEY | OS Key | Cmd | 172 |
| APP | Application | App | 178 |
| GRLESS | Grless |  | 173 |
| ESC | Esc |  | 218 |
| TAB | Tab |  | 219 |
| RET | Return | Enter | 220 |
| SPACE | Space Bar | Spacebar | 221 |
| LINE\_FEED | Line Feed |  | 222 |
| BACK\_SPACE | Backspace | BkSpace | 223 |
| DEL | Delete | Del | 224 |
| SEMI\_COLON | ; |  | 225 |
| PERIOD | . |  | 226 |
| COMMA | , |  | 227 |
| QUOTE | " |  | 228 |
| ACCENT\_GRAVE | \` |  | 229 |
| MINUS | - |  | 230 |
| PLUS | + |  | 231 |
| SLASH | / |  | 232 |
| BACK\_SLASH | \\ |  | 233 |
| EQUAL | = |  | 234 |
| LEFT\_BRACKET | \[ |  | 235 |
| RIGHT\_BRACKET | \] |  | 236 |
| LEFT\_ARROW | Left Arrow | ← | 137 |
| DOWN\_ARROW | Down Arrow | ↓ | 138 |
| RIGHT\_ARROW | Right Arrow | → | 139 |
| UP\_ARROW | Up Arrow | ↑ | 140 |
| NUMPAD\_2 | Numpad 2 | Pad2 | 152 |
| NUMPAD\_4 | Numpad 4 | Pad4 | 154 |
| NUMPAD\_6 | Numpad 6 | Pad6 | 156 |
| NUMPAD\_8 | Numpad 8 | Pad8 | 158 |
| NUMPAD\_1 | Numpad 1 | Pad1 | 151 |
| NUMPAD\_3 | Numpad 3 | Pad3 | 153 |
| NUMPAD\_5 | Numpad 5 | Pad5 | 155 |
| NUMPAD\_7 | Numpad 7 | Pad7 | 157 |
| NUMPAD\_9 | Numpad 9 | Pad9 | 159 |
| NUMPAD\_PERIOD | Numpad . | Pad. | 199 |
| NUMPAD\_SLASH | Numpad / | Pad/ | 161 |
| NUMPAD\_ASTERIX | Numpad \* | Pad\* | 160 |
| NUMPAD\_0 | Numpad 0 | Pad0 | 150 |
| NUMPAD\_MINUS | Numpad - | Pad- | 162 |
| NUMPAD\_ENTER | Numpad Enter | PadEnter | 163 |
| NUMPAD\_PLUS | Numpad + | Pad+ | 164 |
| F1 | F1 |  | 300 |
| F2 | F2 |  | 301 |
| F3 | F3 |  | 302 |
| F4 | F4 |  | 303 |
| F5 | F5 |  | 304 |
| F6 | F6 |  | 305 |
| F7 | F7 |  | 306 |
| F8 | F8 |  | 307 |
| F9 | F9 |  | 308 |
| F10 | F10 |  | 309 |
| F11 | F11 |  | 310 |
| F12 | F12 |  | 311 |
| F13 | F13 |  | 312 |
| F14 | F14 |  | 313 |
| F15 | F15 |  | 314 |
| F16 | F16 |  | 315 |
| F17 | F17 |  | 316 |
| F18 | F18 |  | 317 |
| F19 | F19 |  | 318 |
| F20 | F20 |  | 319 |
| F21 | F21 |  | 320 |
| F22 | F22 |  | 321 |
| F23 | F23 |  | 322 |
| F24 | F24 |  | 323 |
| PAUSE | Pause |  | 165 |
| INSERT | Insert | Ins | 166 |
| HOME | Home |  | 167 |
| PAGE\_UP | Page Up | PgUp | 168 |
| PAGE\_DOWN | Page Down | PgDown | 169 |
| END | End |  | 170 |
| MEDIA\_PLAY | Media Play/Pause | ⏯ | 174 |
| MEDIA\_STOP | Media Stop | ⏹ | 175 |
| MEDIA\_FIRST | Media First | ⏮ | 176 |
| MEDIA\_LAST | Media Last | ⏭ | 177 |
| TEXTINPUT | Text Input | TxtIn | -2 |
| WINDOW\_DEACTIVATE | Window Deactivate |  | 260 |
| TIMER | Timer | Tmr | 272 |
| TIMER0 | Timer 0 | Tmr0 | 273 |
| TIMER1 | Timer 1 | Tmr1 | 274 |
| TIMER2 | Timer 2 | Tmr2 | 275 |
| TIMER\_JOBS | Timer Jobs | TmrJob | 276 |
| TIMER\_AUTOSAVE | Timer Autosave | TmrSave | 277 |
| TIMER\_REPORT | Timer Report | TmrReport | 278 |
| TIMERREGION | Timer Region | TmrReg | 279 |
| NDOF\_MOTION | NDOF Motion | NdofMov | 400 |
| NDOF\_BUTTON\_MENU | NDOF Menu | NdofMenu | 401 |
| NDOF\_BUTTON\_FIT | NDOF Fit | NdofFit | 402 |
| NDOF\_BUTTON\_TOP | NDOF Top | Ndof↑ | 403 |
| NDOF\_BUTTON\_BOTTOM | NDOF Bottom | Ndof↓ | 404 |
| NDOF\_BUTTON\_LEFT | NDOF Left | Ndof← | 405 |
| NDOF\_BUTTON\_RIGHT | NDOF Right | Ndof→ | 406 |
| NDOF\_BUTTON\_FRONT | NDOF Front | NdofFront | 407 |
| NDOF\_BUTTON\_BACK | NDOF Back | NdofBack | 408 |
| NDOF\_BUTTON\_ISO1 | NDOF Isometric 1 | NdofIso1 | 409 |
| NDOF\_BUTTON\_ISO2 | NDOF Isometric 2 | NdofIso2 | 410 |
| NDOF\_BUTTON\_ROLL\_CW | NDOF Roll CW | NdofRCW | 411 |
| NDOF\_BUTTON\_ROLL\_CCW | NDOF Roll CCW | NdofRCCW | 412 |
| NDOF\_BUTTON\_SPIN\_CW | NDOF Spin CW | NdofSCW | 413 |
| NDOF\_BUTTON\_SPIN\_CCW | NDOF Spin CCW | NdofSCCW | 414 |
| NDOF\_BUTTON\_TILT\_CW | NDOF Tilt CW | NdofTCW | 415 |
| NDOF\_BUTTON\_TILT\_CCW | NDOF Tilt CCW | NdofTCCW | 416 |
| NDOF\_BUTTON\_ROTATE | NDOF Rotate | NdofRot | 417 |
| NDOF\_BUTTON\_PANZOOM | NDOF Pan/Zoom | NdofPanZoom | 418 |
| NDOF\_BUTTON\_DOMINANT | NDOF Dominant | NdofDom | 419 |
| NDOF\_BUTTON\_PLUS | NDOF Plus | Ndof+ | 420 |
| NDOF\_BUTTON\_MINUS | NDOF Minus | Ndof- | 421 |
| NDOF\_BUTTON\_V1 | NDOF View 1 | NdofView1 | 422 |
| NDOF\_BUTTON\_V2 | NDOF View 2 | NdofView2 | 423 |
| NDOF\_BUTTON\_V3 | NDOF View 3 | NdofView3 | 424 |
| NDOF\_BUTTON\_SAVE\_V1 | NDOF Save View 1 | NdofSaveView1 | 446 |
| NDOF\_BUTTON\_SAVE\_V2 | NDOF Save View 2 | NdofSaveView2 | 447 |
| NDOF\_BUTTON\_SAVE\_V3 | NDOF Save View 3 | NdofSaveView3 | 448 |
| NDOF\_BUTTON\_1 | NDOF Button 1 | NdofB1 | 426 |
| NDOF\_BUTTON\_2 | NDOF Button 2 | NdofB2 | 427 |
| NDOF\_BUTTON\_3 | NDOF Button 3 | NdofB3 | 428 |
| NDOF\_BUTTON\_4 | NDOF Button 4 | NdofB4 | 429 |
| NDOF\_BUTTON\_5 | NDOF Button 5 | NdofB5 | 430 |
| NDOF\_BUTTON\_6 | NDOF Button 6 | NdofB6 | 431 |
| NDOF\_BUTTON\_7 | NDOF Button 7 | NdofB7 | 432 |
| NDOF\_BUTTON\_8 | NDOF Button 8 | NdofB8 | 433 |
| NDOF\_BUTTON\_9 | NDOF Button 9 | NdofB9 | 434 |
| NDOF\_BUTTON\_10 | NDOF Button 10 | NdofB10 | 435 |
| NDOF\_BUTTON\_11 | NDOF Button 11 | NdofB11 | 436 |
| NDOF\_BUTTON\_12 | NDOF Button 12 | NdofB12 | 437 |
| ACTIONZONE\_AREA | ActionZone Area | AZone Area | 20480 |
| ACTIONZONE\_REGION | ActionZone Region | AZone Region | 20481 |
| ACTIONZONE\_FULLSCREEN | ActionZone Fullscreen | AZone FullScr | 20497 |
| XR\_ACTION | XR Action |  | 20528 |

### 3. value — input

- `identifier`: `"value"`
- `name`: `"Value"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `true`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"NOTHING"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| ANY | Any |  | -1 |
| PRESS | Press |  | 1 |
| RELEASE | Release |  | 2 |
| CLICK | Click |  | 3 |
| DOUBLE\_CLICK | Double Click |  | 4 |
| CLICK\_DRAG | Click Drag |  | 5 |
| NOTHING | Nothing |  | 0 |

### 4. any — input

- `identifier`: `"any"`
- `name`: `"Any"`
- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `false`

### 5. shift — input

- `identifier`: `"shift"`
- `name`: `"Shift"`
- `type`: `"INT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `-1`
- `hard_max`: `1`
- `soft_min`: `-1`
- `soft_max`: `1`
- `step`: `1`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `0`

### 6. ctrl — input

- `identifier`: `"ctrl"`
- `name`: `"Ctrl"`
- `type`: `"INT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `-1`
- `hard_max`: `1`
- `soft_min`: `-1`
- `soft_max`: `1`
- `step`: `1`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `0`

### 7. alt — input

- `identifier`: `"alt"`
- `name`: `"Alt"`
- `type`: `"INT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `-1`
- `hard_max`: `1`
- `soft_min`: `-1`
- `soft_max`: `1`
- `step`: `1`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `0`

### 8. oskey — input

- `identifier`: `"oskey"`
- `name`: `"OS Key"`
- `type`: `"INT"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `hard_min`: `-1`
- `hard_max`: `1`
- `soft_min`: `-1`
- `soft_max`: `1`
- `step`: `1`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `0`

### 9. key\_modifier — input

- `identifier`: `"key_modifier"`
- `name`: `"Key Modifier"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"NONE"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| NONE |  |  | 0 |
| LEFTMOUSE | Left Mouse | LMB | 1 |
| MIDDLEMOUSE | Middle Mouse | MMB | 2 |
| RIGHTMOUSE | Right Mouse | RMB | 3 |
| BUTTON4MOUSE | Button4 Mouse | MB4 | 7 |
| BUTTON5MOUSE | Button5 Mouse | MB5 | 8 |
| BUTTON6MOUSE | Button6 Mouse | MB6 | 18 |
| BUTTON7MOUSE | Button7 Mouse | MB7 | 19 |
| PEN | Pen |  | 26 |
| ERASER | Eraser |  | 27 |
| MOUSEMOVE | Mouse Move | MsMov | 4 |
| INBETWEEN\_MOUSEMOVE | In-between Move | MsSubMov | 17 |
| TRACKPADPAN | Mouse/Trackpad Pan | MsPan | 14 |
| TRACKPADZOOM | Mouse/Trackpad Zoom | MsZoom | 15 |
| MOUSEROTATE | Mouse/Trackpad Rotate | MsRot | 16 |
| MOUSESMARTZOOM | Mouse/Trackpad Smart Zoom | MsSmartZoom | 23 |
| WHEELUPMOUSE | Wheel Up | WhUp | 10 |
| WHEELDOWNMOUSE | Wheel Down | WhDown | 11 |
| WHEELINMOUSE | Wheel In | WhIn | 12 |
| WHEELOUTMOUSE | Wheel Out | WhOut | 13 |
| A | A |  | 97 |
| B | B |  | 98 |
| C | C |  | 99 |
| D | D |  | 100 |
| E | E |  | 101 |
| F | F |  | 102 |
| G | G |  | 103 |
| H | H |  | 104 |
| I | I |  | 105 |
| J | J |  | 106 |
| K | K |  | 107 |
| L | L |  | 108 |
| M | M |  | 109 |
| N | N |  | 110 |
| O | O |  | 111 |
| P | P |  | 112 |
| Q | Q |  | 113 |
| R | R |  | 114 |
| S | S |  | 115 |
| T | T |  | 116 |
| U | U |  | 117 |
| V | V |  | 118 |
| W | W |  | 119 |
| X | X |  | 120 |
| Y | Y |  | 121 |
| Z | Z |  | 122 |
| ZERO | 0 |  | 48 |
| ONE | 1 |  | 49 |
| TWO | 2 |  | 50 |
| THREE | 3 |  | 51 |
| FOUR | 4 |  | 52 |
| FIVE | 5 |  | 53 |
| SIX | 6 |  | 54 |
| SEVEN | 7 |  | 55 |
| EIGHT | 8 |  | 56 |
| NINE | 9 |  | 57 |
| LEFT\_CTRL | Left Ctrl | CtrlL | 212 |
| LEFT\_ALT | Left Alt | AltL | 213 |
| LEFT\_SHIFT | Left Shift | ShiftL | 217 |
| RIGHT\_ALT | Right Alt | AltR | 214 |
| RIGHT\_CTRL | Right Ctrl | CtrlR | 215 |
| RIGHT\_SHIFT | Right Shift | ShiftR | 216 |
| OSKEY | OS Key | Cmd | 172 |
| APP | Application | App | 178 |
| GRLESS | Grless |  | 173 |
| ESC | Esc |  | 218 |
| TAB | Tab |  | 219 |
| RET | Return | Enter | 220 |
| SPACE | Space Bar | Spacebar | 221 |
| LINE\_FEED | Line Feed |  | 222 |
| BACK\_SPACE | Backspace | BkSpace | 223 |
| DEL | Delete | Del | 224 |
| SEMI\_COLON | ; |  | 225 |
| PERIOD | . |  | 226 |
| COMMA | , |  | 227 |
| QUOTE | " |  | 228 |
| ACCENT\_GRAVE | \` |  | 229 |
| MINUS | - |  | 230 |
| PLUS | + |  | 231 |
| SLASH | / |  | 232 |
| BACK\_SLASH | \\ |  | 233 |
| EQUAL | = |  | 234 |
| LEFT\_BRACKET | \[ |  | 235 |
| RIGHT\_BRACKET | \] |  | 236 |
| LEFT\_ARROW | Left Arrow | ← | 137 |
| DOWN\_ARROW | Down Arrow | ↓ | 138 |
| RIGHT\_ARROW | Right Arrow | → | 139 |
| UP\_ARROW | Up Arrow | ↑ | 140 |
| NUMPAD\_2 | Numpad 2 | Pad2 | 152 |
| NUMPAD\_4 | Numpad 4 | Pad4 | 154 |
| NUMPAD\_6 | Numpad 6 | Pad6 | 156 |
| NUMPAD\_8 | Numpad 8 | Pad8 | 158 |
| NUMPAD\_1 | Numpad 1 | Pad1 | 151 |
| NUMPAD\_3 | Numpad 3 | Pad3 | 153 |
| NUMPAD\_5 | Numpad 5 | Pad5 | 155 |
| NUMPAD\_7 | Numpad 7 | Pad7 | 157 |
| NUMPAD\_9 | Numpad 9 | Pad9 | 159 |
| NUMPAD\_PERIOD | Numpad . | Pad. | 199 |
| NUMPAD\_SLASH | Numpad / | Pad/ | 161 |
| NUMPAD\_ASTERIX | Numpad \* | Pad\* | 160 |
| NUMPAD\_0 | Numpad 0 | Pad0 | 150 |
| NUMPAD\_MINUS | Numpad - | Pad- | 162 |
| NUMPAD\_ENTER | Numpad Enter | PadEnter | 163 |
| NUMPAD\_PLUS | Numpad + | Pad+ | 164 |
| F1 | F1 |  | 300 |
| F2 | F2 |  | 301 |
| F3 | F3 |  | 302 |
| F4 | F4 |  | 303 |
| F5 | F5 |  | 304 |
| F6 | F6 |  | 305 |
| F7 | F7 |  | 306 |
| F8 | F8 |  | 307 |
| F9 | F9 |  | 308 |
| F10 | F10 |  | 309 |
| F11 | F11 |  | 310 |
| F12 | F12 |  | 311 |
| F13 | F13 |  | 312 |
| F14 | F14 |  | 313 |
| F15 | F15 |  | 314 |
| F16 | F16 |  | 315 |
| F17 | F17 |  | 316 |
| F18 | F18 |  | 317 |
| F19 | F19 |  | 318 |
| F20 | F20 |  | 319 |
| F21 | F21 |  | 320 |
| F22 | F22 |  | 321 |
| F23 | F23 |  | 322 |
| F24 | F24 |  | 323 |
| PAUSE | Pause |  | 165 |
| INSERT | Insert | Ins | 166 |
| HOME | Home |  | 167 |
| PAGE\_UP | Page Up | PgUp | 168 |
| PAGE\_DOWN | Page Down | PgDown | 169 |
| END | End |  | 170 |
| MEDIA\_PLAY | Media Play/Pause | ⏯ | 174 |
| MEDIA\_STOP | Media Stop | ⏹ | 175 |
| MEDIA\_FIRST | Media First | ⏮ | 176 |
| MEDIA\_LAST | Media Last | ⏭ | 177 |
| TEXTINPUT | Text Input | TxtIn | -2 |
| WINDOW\_DEACTIVATE | Window Deactivate |  | 260 |
| TIMER | Timer | Tmr | 272 |
| TIMER0 | Timer 0 | Tmr0 | 273 |
| TIMER1 | Timer 1 | Tmr1 | 274 |
| TIMER2 | Timer 2 | Tmr2 | 275 |
| TIMER\_JOBS | Timer Jobs | TmrJob | 276 |
| TIMER\_AUTOSAVE | Timer Autosave | TmrSave | 277 |
| TIMER\_REPORT | Timer Report | TmrReport | 278 |
| TIMERREGION | Timer Region | TmrReg | 279 |
| NDOF\_MOTION | NDOF Motion | NdofMov | 400 |
| NDOF\_BUTTON\_MENU | NDOF Menu | NdofMenu | 401 |
| NDOF\_BUTTON\_FIT | NDOF Fit | NdofFit | 402 |
| NDOF\_BUTTON\_TOP | NDOF Top | Ndof↑ | 403 |
| NDOF\_BUTTON\_BOTTOM | NDOF Bottom | Ndof↓ | 404 |
| NDOF\_BUTTON\_LEFT | NDOF Left | Ndof← | 405 |
| NDOF\_BUTTON\_RIGHT | NDOF Right | Ndof→ | 406 |
| NDOF\_BUTTON\_FRONT | NDOF Front | NdofFront | 407 |
| NDOF\_BUTTON\_BACK | NDOF Back | NdofBack | 408 |
| NDOF\_BUTTON\_ISO1 | NDOF Isometric 1 | NdofIso1 | 409 |
| NDOF\_BUTTON\_ISO2 | NDOF Isometric 2 | NdofIso2 | 410 |
| NDOF\_BUTTON\_ROLL\_CW | NDOF Roll CW | NdofRCW | 411 |
| NDOF\_BUTTON\_ROLL\_CCW | NDOF Roll CCW | NdofRCCW | 412 |
| NDOF\_BUTTON\_SPIN\_CW | NDOF Spin CW | NdofSCW | 413 |
| NDOF\_BUTTON\_SPIN\_CCW | NDOF Spin CCW | NdofSCCW | 414 |
| NDOF\_BUTTON\_TILT\_CW | NDOF Tilt CW | NdofTCW | 415 |
| NDOF\_BUTTON\_TILT\_CCW | NDOF Tilt CCW | NdofTCCW | 416 |
| NDOF\_BUTTON\_ROTATE | NDOF Rotate | NdofRot | 417 |
| NDOF\_BUTTON\_PANZOOM | NDOF Pan/Zoom | NdofPanZoom | 418 |
| NDOF\_BUTTON\_DOMINANT | NDOF Dominant | NdofDom | 419 |
| NDOF\_BUTTON\_PLUS | NDOF Plus | Ndof+ | 420 |
| NDOF\_BUTTON\_MINUS | NDOF Minus | Ndof- | 421 |
| NDOF\_BUTTON\_V1 | NDOF View 1 | NdofView1 | 422 |
| NDOF\_BUTTON\_V2 | NDOF View 2 | NdofView2 | 423 |
| NDOF\_BUTTON\_V3 | NDOF View 3 | NdofView3 | 424 |
| NDOF\_BUTTON\_SAVE\_V1 | NDOF Save View 1 | NdofSaveView1 | 446 |
| NDOF\_BUTTON\_SAVE\_V2 | NDOF Save View 2 | NdofSaveView2 | 447 |
| NDOF\_BUTTON\_SAVE\_V3 | NDOF Save View 3 | NdofSaveView3 | 448 |
| NDOF\_BUTTON\_1 | NDOF Button 1 | NdofB1 | 426 |
| NDOF\_BUTTON\_2 | NDOF Button 2 | NdofB2 | 427 |
| NDOF\_BUTTON\_3 | NDOF Button 3 | NdofB3 | 428 |
| NDOF\_BUTTON\_4 | NDOF Button 4 | NdofB4 | 429 |
| NDOF\_BUTTON\_5 | NDOF Button 5 | NdofB5 | 430 |
| NDOF\_BUTTON\_6 | NDOF Button 6 | NdofB6 | 431 |
| NDOF\_BUTTON\_7 | NDOF Button 7 | NdofB7 | 432 |
| NDOF\_BUTTON\_8 | NDOF Button 8 | NdofB8 | 433 |
| NDOF\_BUTTON\_9 | NDOF Button 9 | NdofB9 | 434 |
| NDOF\_BUTTON\_10 | NDOF Button 10 | NdofB10 | 435 |
| NDOF\_BUTTON\_11 | NDOF Button 11 | NdofB11 | 436 |
| NDOF\_BUTTON\_12 | NDOF Button 12 | NdofB12 | 437 |
| ACTIONZONE\_AREA | ActionZone Area | AZone Area | 20480 |
| ACTIONZONE\_REGION | ActionZone Region | AZone Region | 20481 |
| ACTIONZONE\_FULLSCREEN | ActionZone Fullscreen | AZone FullScr | 20497 |
| XR\_ACTION | XR Action |  | 20528 |

### 10. direction — input

- `identifier`: `"direction"`
- `name`: `"Direction"`
- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `unit`: `"NONE"`
- `srna`: `null`
- `default`: `"ANY"`
- `enum_scope`: `"Static items exposed by RNA; dynamic context-dependent items may be absent."`

Static enum items recorded in this process:

| Identifier | Display name | Description | Value |
|---|---|---|---|
| ANY | Any |  | -1 |
| NORTH | North |  | 1 |
| NORTH\_EAST | North-East |  | 2 |
| EAST | East |  | 3 |
| SOUTH\_EAST | South-East |  | 4 |
| SOUTH | South |  | 5 |
| SOUTH\_WEST | South-West |  | 6 |
| WEST | West |  | 7 |
| NORTH\_WEST | North-West |  | 8 |

### 11. repeat — input

> When set, accept key-repeat events

- `identifier`: `"repeat"`
- `name`: `"Repeat"`
- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0,0,0]`
- `unit`: `"NONE"`
- `default_array`: `[]`
- `srna`: `null`
- `default`: `false`

### 12. item — output

> Added key map item

- `identifier`: `"item"`
- `name`: `"Item"`
- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `true`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `unit`: `"NONE"`
- `fixed_type`: `"KeyMapItem"`
- `srna`: `null`

## Recorded type relationships

- [item.fixed\_type → KeyMapItem](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Types/KeyMapItem.md) · [documented own members](../KeyMapItem/INDEX.md)

## Provenance

Snapshot `944a576567582c8d9c3d61d8b06ee9057a8aa795f70604a65d1989c9f6c68158`; record `108131624abb05e0c263598fed76e9b283801760645525397e4c2a80c38688b3`. [Original complete RNA snapshot](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json); [Source acquisition receipt](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json).

The following match locates the **owning type declaration**, not the exact member implementation:

- [source/blender/makesrna/intern/rna\_wm.cc:2737](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_wm.cc#L2737) · [preserved source](../../../../Motion%20Atlas/Blender%20Python%20API%20Reference/Sources/source/blender/makesrna/intern/rna_wm.cc)

Attribution: Blender Authors and upstream contributors. This rearrangement is GPL-3.0-or-later; original source-file notices remain intact.
