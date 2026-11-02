---
title: StudioStyleGuideColor — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/StudioStyleGuideColor.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StudioStyleGuideColor.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StudioStyleGuideColor

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StudioStyleGuideColor.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An enum that lists color roles used by Studio themes, passed to
[StudioTheme:GetColor()](../classes/StudioTheme.md) to retrieve the correct theme color for a given
UI element in a plugin.


Named color roles in Roblox Studio's theming system. Each item is a UI color
slot, not a literal color. Pass with [StudioStyleGuideModifier](StudioStyleGuideModifier.md) to
[StudioTheme:GetColor()](../classes/StudioTheme.md) to get the active theme's [Color3](../datatypes/Color3.md) so
plugin widgets adapt when the user switches Light/Dark themes.


## Items

### MainBackground

The primary background color used by the toolbar and windows.


**Value:** 0

### Titlebar

The color of windows' title bars.


**Value:** 1

### Dropdown

The color of dropdown menus, like those found in the Properties window.


**Value:** 2

### Tooltip

The background color of tooltips, like those seen when hovering over
buttons on the toolbar or properties in the Properties window.


**Value:** 3

### Notification

The background color of message box and dialog notification panels.


**Value:** 4

### ScrollBar

The color of scrollbar handles, like those seen in the Explorer window.


**Value:** 5

### ScrollBarBackground

The background color of scrollbars, like those seen in the Explorer
window.


**Value:** 6

### TabBar

The background color of the tab bar, like the one where the script editor
is opened.


**Value:** 7

### Tab

The color of tabs on the tab bar, like the ones opened when the script
editor is opened.


**Value:** 8

### FilterButtonDefault

The default background color of filter buttons in the Script Analysis
widget.


**Value:** 9

### FilterButtonHover

The background color of filter buttons in the Script Analysis widget when
hovered.


**Value:** 10

### FilterButtonChecked

The background color of filter buttons in the Script Analysis widget when
they are in a checked (active) state.


**Value:** 11

### FilterButtonAccent

The accent color drawn on the top and left edges of filter buttons in the
Script Analysis widget.


**Value:** 12

### FilterButtonBorder

The border color of filter buttons in the Script Analysis widget.


**Value:** 13

### FilterButtonBorderAlt

The border color of filter buttons in the Script Analysis widget when they
are hovered or checked.


**Value:** 14

### RibbonTab

The color of a tab on the toolbar menu.


**Value:** 15

### RibbonTabTopBar

The background color of the toolbar.


**Value:** 16

### Button

The background color of clickable buttons.


**Value:** 17

### MainButton

The background color of clickable buttons that are the primary action.


**Value:** 18

### RibbonButton

The background color of buttons on the toolbar.


**Value:** 19

### ViewPortBackground

The background color of the game viewport.


**Value:** 20

### InputFieldBackground

The background color of input fields, like those found in the Explorer
window.


**Value:** 21

### Item

The background color of items listed in the Explorer and Properties
windows.


**Value:** 22

### TableItem

The background color of row items in table views such as the Game Settings
window.


**Value:** 23

### CategoryItem

The background color of category header items in the Properties widget.


**Value:** 24

### GameSettingsTableItem

The color of items within tables in the settings window.


**Value:** 25

### GameSettingsTooltip

The color of tooltips in the settings window.


**Value:** 26

### EmulatorBar

The color of the bar shown when the mobile emulator is active.


**Value:** 27

### EmulatorDropDown

The color of the device and physical size dropdowns in the emulator bar.


**Value:** 28

### ColorPickerFrame

The background color of the color picker.


**Value:** 29

### CurrentMarker

The color of the current-item marker, such as the blue selection indicator
in the logout menu in the Light theme.


**Value:** 30

### Border

The color of borders, like those found in the Properties window.


**Value:** 31

### DropShadow

The color used for drop-shadow decorations on floating panels and menus.


**Value:** 32

### Shadow

The color of shadows rendered under floating items like dropdowns.


**Value:** 33

### Light

The light role color from the Qt widget palette, used for the lightest
shading of 3D widget effects.


**Value:** 34

### Dark

The dark role color from the Qt widget palette, used for the darkest
shading of 3D widget effects.


**Value:** 35

### Mid

The mid role color from the Qt widget palette, used between the button and
dark shading for 3D widget effects.


**Value:** 36

### MainText

The primary text color used throughout Studio's UI.


**Value:** 37

### SubText

The color of secondary text such as status labels shown in the Team Create
widget for offline users and place owners.


**Value:** 38

### TitlebarText

The text color displayed in dock widget title bars and Ribbon tabs.


**Value:** 39

### BrightText

The color of text displayed inside input fields and other high-contrast
contexts.


**Value:** 40

### DimmedText

The color of placeholder or dimmed text shown in empty input fields.


**Value:** 41

### LinkText

The color of hyperlink text in Studio panels and documentation views.


**Value:** 42

### WarningText

The color of warning messages, such as those displayed in the Output
window.


**Value:** 43

### ErrorText

The color of error messages, such as those displayed in the Output window.


**Value:** 44

### InfoText

The color of informational messages, such as those displayed in the Output
window.


**Value:** 45

### SensitiveText

The color used to display sensitive information text, such as certain
messages in the Output window.


**Value:** 46

### ScriptSideWidget

The background color of the Script Editor's side gutter, which displays
fold icons and breakpoint markers.


**Value:** 47

### ScriptBackground

The background color of the Script Editor canvas.


**Value:** 48

### ScriptText

The default text color for unclassified tokens in the Script Editor.


**Value:** 49

### ScriptSelectionText

The foreground text color of the active text selection in the Script
Editor.


**Value:** 50

### ScriptSelectionBackground

The background color of the active text selection in the Script Editor.


**Value:** 51

### ScriptFindSelectionBackground

The background color of text matched by the current find query in the
Script Editor.


**Value:** 52

### ScriptMatchingWordSelectionBackground

The background color of all occurrences of the word under the cursor
highlighted as matching selections in the Script Editor.


**Value:** 53

### ScriptOperator

The color of operator symbols in the Script Editor.


**Value:** 54

### ScriptNumber

The color of numeric literals in the Script Editor.


**Value:** 55

### ScriptString

The color of string literals in the Script Editor.


**Value:** 56

### ScriptComment

The color of comment text in the Script Editor.


**Value:** 57

### ScriptKeyword

The color of Lua reserved keywords that don't have a more specific color
role in the Script Editor.


**Value:** 58

### ScriptBuiltInFunction

The color of recognized built-in global identifiers in the Script Editor,
including non-function globals.


**Value:** 59

### ScriptWarning

The color of warning markers and underlines in the Script Editor.


**Value:** 60

### ScriptError

The color of error markers and underlines in the Script Editor.


**Value:** 61

### ScriptInformation

The color of informational diagnostic markers in the Script Editor.


**Value:** 62

### ScriptHint

The color of hint diagnostic underlines and scrollbar markers in the
Script Editor.


**Value:** 63

### ScriptWhitespace

The color of rendered whitespace characters (spaces and tabs) when
whitespace display is enabled in the Script Editor.


**Value:** 64

### ScriptRuler

The color of the column ruler line displayed in the Script Editor when the
ruler is enabled.


**Value:** 65

### DocViewCodeBackground

The background color of inline code blocks in the Script Editor's
documentation view.


**Value:** 66

### DebuggerCurrentLine

The highlight color applied to the line currently paused on in the script
debugger.


**Value:** 67

### DebuggerErrorLine

The highlight color applied to a line that caused a debugger error or
runtime exception.


**Value:** 68

### DiffFilePathText

The text color of the file path displayed in the header row of a diff
view.


**Value:** 69

### DiffTextHunkInfo

The text color of hunk-info lines (the `@@` header rows) in the diff view.


**Value:** 70

### DiffTextNoChange

The text color of unchanged context lines in the diff view.


**Value:** 71

### DiffTextAddition

The text color of added lines in the diff view.


**Value:** 72

### DiffTextDeletion

The text color of deleted lines in the diff view.


**Value:** 73

### DiffTextSeparatorBackground

The background color of hunk-separator rows in the diff view text area.


**Value:** 74

### DiffTextNoChangeBackground

The background color of unchanged context lines in the diff view.


**Value:** 75

### DiffTextAdditionBackground

The background color of added lines in the diff view.


**Value:** 76

### DiffTextDeletionBackground

The background color of deleted lines in the diff view.


**Value:** 77

### DiffLineNum

The text color of line numbers in the diff view gutter.


**Value:** 78

### DiffLineNumSeparatorBackground

The background color of line-number cells in the diff gutter for
hunk-separator rows.


**Value:** 79

### DiffLineNumNoChangeBackground

The background color of line-number cells in the diff gutter for unchanged
lines.


**Value:** 80

### DiffLineNumAdditionBackground

The background color of line-number cells in the diff gutter for added
lines.


**Value:** 81

### DiffLineNumDeletionBackground

The background color of line-number cells in the diff gutter for deleted
lines.


**Value:** 82

### DiffFilePathBackground

The background color of the file-path header row in a diff view.


**Value:** 83

### DiffFilePathBorder

The border color of the file-path header row in a diff view.


**Value:** 84

### ChatIncomingBgColor

The background color of incoming messages in the Studio chat widget.


**Value:** 85

### ChatIncomingTextColor

The text color of incoming messages in the Studio chat widget.


**Value:** 86

### ChatOutgoingBgColor

The background color of outgoing messages in the Studio chat widget.


**Value:** 87

### ChatOutgoingTextColor

The text color of outgoing messages in the Studio chat widget.


**Value:** 88

### ChatModeratedMessageColor

The color used to display moderated or filtered messages in the Studio
chat widget.


**Value:** 89

### Separator

The color of separator lines that divide sections within Studio panels.


**Value:** 90

### ButtonBorder

The border color of standard clickable buttons.


**Value:** 91

### ButtonText

The label text color of standard clickable buttons.


**Value:** 92

### InputFieldBorder

The border color of text input fields throughout Studio.


**Value:** 93

### CheckedFieldBackground

The background color of checkbox and checked-state input fields.


**Value:** 94

### CheckedFieldBorder

The border color of checkbox and checked-state input fields.


**Value:** 95

### CheckedFieldIndicator

The color of the check mark or indicator drawn inside a checked input
field.


**Value:** 96

### HeaderSection

The background color of section header rows in Studio widgets such as the
Properties window.


**Value:** 97

### Midlight

The midlight role color from the Qt widget palette, used between the
button and light shading for 3D widget effects.


**Value:** 98

### StatusBar

The color of the status bar shown at the bottom of Studio, if it is
visible.


**Value:** 99

### DialogButton

The background color of standard buttons in modal dialog boxes.


**Value:** 100

### DialogButtonText

The label text color of standard buttons in modal dialog boxes.


**Value:** 101

### DialogButtonBorder

The border color of standard buttons in modal dialog boxes.


**Value:** 102

### DialogMainButton

The background color of the primary action button (such as OK or Save) in
modal dialog boxes.


**Value:** 103

### DialogMainButtonText

The label text color of the primary action button in modal dialog boxes.


**Value:** 104

### InfoBarWarningBackground

The background color of the warning bar that appears at the top of a
widget to surface important notices.


**Value:** 105

### InfoBarWarningText

The text color of warning messages inside the info bar warning strip.


**Value:** 106

### ScriptEditorCurrentLine

The background highlight color applied to the line containing the cursor
in the Script Editor.


**Value:** 107

### ScriptMethod

The color of function-call target identifiers in the Script Editor,
including bare functions and indexed methods.


**Value:** 108

### ScriptProperty

The color of property name identifiers in the Script Editor.


**Value:** 109

### ScriptNil

The color of the `nil` literal in the Script Editor.


**Value:** 110

### ScriptBool

The color of boolean literals (`true` and `false`) in the Script Editor.


**Value:** 111

### ScriptFunction

The color of the `function` keyword token in the Script Editor.


**Value:** 112

### ScriptLocal

The color of the `local` keyword in the Script Editor.


**Value:** 113

### ScriptSelf

The color of the `self` identifier in the Script Editor.


**Value:** 114

### ScriptLuauKeyword

The color of Luau-specific keywords (such as type annotation keywords) in
the Script Editor.


**Value:** 115

### ScriptFunctionName

The color of function name identifiers in the Script Editor.


**Value:** 116

### ScriptTodo

The highlight color applied to TODO annotations in script comments.


**Value:** 117

### ScriptBracket

The color of parentheses, braces, and square brackets in the Script
Editor.


**Value:** 118

### AttributeCog

The color of the attribute cog icon shown in the Properties widget.


**Value:** 119

### AICOOverlayText

The text color used inside the AI companion (AICO) overlay panel.


**Value:** 128

### AICOOverlayButtonBackground

The background color of buttons in the AI companion (AICO) overlay panel.


**Value:** 129

### AICOOverlayButtonBackgroundHover

The background color of buttons in the AI companion (AICO) overlay panel
when hovered.


**Value:** 130

### AICOOverlayButtonBackgroundPressed

The background color of buttons in the AI companion (AICO) overlay panel
when pressed.


**Value:** 131

### OnboardingCover

The overlay color used to dim non-focused areas during onboarding flows.


**Value:** 132

### OnboardingHighlight

The highlight color used to draw attention to a UI element during
onboarding flows.


**Value:** 133

### OnboardingShadow

The shadow color used beneath highlighted elements during onboarding
flows.


**Value:** 134

### BreakpointMarker

The color of the breakpoint marker shown in the script editor gutter.


**Value:** 136

### DiffLineNumHover

The text color of line numbers in the diff gutter when hovered.


**Value:** 137

### DiffLineNumSeparatorBackgroundHover

The background color of line-number cells in the diff gutter for
hunk-separator rows when hovered.


**Value:** 138

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
