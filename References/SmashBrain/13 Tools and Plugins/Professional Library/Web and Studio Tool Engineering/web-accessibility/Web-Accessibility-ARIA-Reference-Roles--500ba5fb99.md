---
title: MDN — WAI-ARIA Roles
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1117aae00fecf01a81c93c3c9fea2513c0ee24d17c4b8731d36c85226fda65e7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1832
---

# MDN — WAI-ARIA Roles

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using ARIA: Roles, states, and properties](Web-Accessibility-ARIA-Guides-Techniques--2520a0a9d8.md) · [ARIA states and properties (attributes)](Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md) · [ARIA: alert role](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md) · [ARIA: alertdialog role](Web-Accessibility-ARIA-Reference-Roles-alertdialog_role--2584cb4d60.md) · [ARIA: application role](Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md) · [ARIA: article role](Web-Accessibility-ARIA-Reference-Roles-article_role--5bf4418c02.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

ARIA roles provide semantic meaning to content, allowing screen readers and other tools to present and support interaction with an object in a way that is consistent with user expectations of that type of object. <abbr>ARIA</abbr> roles can be used to describe elements that don't natively exist in HTML or exist but don't yet have full browser support.

By default, many semantic elements in HTML have a role; for example, `<input type="radio">` has the "radio" role. Non-semantic elements in HTML do not have a role; `<div>` and `<span>` without added semantics return `null`. The `role` attribute can provide semantics.

ARIA roles are added to HTML elements using `role="role type"`, where _role type_ is the name of a role in the ARIA specification. Some roles require the inclusion of associated ARIA states or properties; others are only valid in association with other roles.

For example, `<ul role="tabpanel">` will be announced as a 'tab panel' by screen readers. However, if the tab panel doesn't have nested tabs, the element with the tabpanel role is not in fact a tab panel and accessibility has actually been negatively impacted.

The [ARIA states and properties](Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md) associated with each role are included in the role's pages, with each attribute also having a dedicated page.

## ARIA role types

There are 6 categories of ARIA roles:

### 1. Document structure roles

Document Structure roles are used to provide a structural description for a section of content. Most of these roles should no longer be used as browsers now support semantic HTML elements with the same meaning. The roles without HTML equivalents, such as presentation, toolbar and tooltip roles, provide information on the document structure to assistive technologies such as screen readers as equivalent native HTML tags are not available.

- [`toolbar`](Web-Accessibility-ARIA-Reference-Roles-toolbar_role--a7c3f46f37.md)
- [`tooltip`](Web-Accessibility-ARIA-Reference-Roles-tooltip_role--c24ba6caf9.md)
- [`feed`](Web-Accessibility-ARIA-Reference-Roles-feed_role--9c6266a184.md)
- [`math`](Web-Accessibility-ARIA-Reference-Roles-math_role--df7a78150f.md)
- [`presentation`](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) / [`none`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role)
- [`note`](Web-Accessibility-ARIA-Reference-Roles-note_role--cef3ea0f31.md)

For most document structure roles, semantic HTML equivalent elements are available and supported. Avoid using:

- [`application`](Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md)
- [`article`](Web-Accessibility-ARIA-Reference-Roles-article_role--5bf4418c02.md) (use [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md))
- [`cell`](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md) (use [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md))
- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) (use `{{HTMLElement('th', '&lt;th scope="col">')}}`)
- [`definition`](Web-Accessibility-ARIA-Reference-Roles-definition_role--5b71a35241.md) (use [dfn](../web-html/Web-HTML-Reference-Elements-dfn--3affc09770.md))
- [`directory`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/directory_role)
- [`document`](Web-Accessibility-ARIA-Reference-Roles-document_role--afcefd73d0.md)
- [`figure`](Web-Accessibility-ARIA-Reference-Roles-figure_role--0dfe2c19e1.md) (use [figure](../web-html/Web-HTML-Reference-Elements-figure--c1406edaad.md) instead)
- [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md)
- [`heading`](Web-Accessibility-ARIA-Reference-Roles-heading_role--4d9b789773.md) (use [h1](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) through [h6](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md))
- [`img`](Web-Accessibility-ARIA-Reference-Roles-img_role--01698c8f02.md) (use [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) or [picture](../web-html/Web-HTML-Reference-Elements-picture--c421fc8c64.md) instead)
- [`list`](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) (use either [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) or [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) instead)
- [`listitem`](Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md) (use [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) instead)
- [`meter`](Web-Accessibility-ARIA-Reference-Roles-meter_role--fca6dacd73.md) (use [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) instead)
- [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md) (use the [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) with [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md))
- [`rowgroup`](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md) (use [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) and [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md))
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md) (use `{{HTMLElement('th','&lt;th scope="row">')}}`)
- [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md) (use [hr](../web-html/Web-HTML-Reference-Elements-hr--77f78e7360.md) if it doesn't have focus)
- [`table`](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md) (use [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md))
- [`term`](Web-Accessibility-ARIA-Reference-Roles-term_role--5953c0de4d.md) (use [dfn](../web-html/Web-HTML-Reference-Elements-dfn--3affc09770.md))

These are included for completeness, but in most cases are rarely, if ever, useful:

- [`associationlist`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`associationlistitemkey`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`associationlistitemvalue`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`blockquote`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`caption`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`code`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`deletion`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`emphasis`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`insertion`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`paragraph`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`strong`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`subscript`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`superscript`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`time`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)

Graphics roles are defined in the [WAI-ARIA Graphics Module](https://w3c.github.io/graphics-aria/) and are used to define the structure and semantic meaning of graphical content. They are subclasses of the `document`, `group`, and `img` roles.

- [`graphics-document`](Web-Accessibility-ARIA-Reference-Roles-graphics-document_role--51e00a271a.md)
- [`graphics-object`](Web-Accessibility-ARIA-Reference-Roles-graphics-object_role--71809c8e15.md)
- [`graphics-symbol`](Web-Accessibility-ARIA-Reference-Roles-graphics-symbol_role--6fe3a8442b.md)

### 2. Widget roles

Widget roles are used to define common interactive patterns. Like document structure roles, some widget roles have the same semantics as well-supported native HTML elements, and therefore should be avoided. The key difference is that widget roles typically require JavaScript for interaction, while document structure roles often do not.

- [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md)
- [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md)
- [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md) (when focusable)
- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)
- [`switch`](Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md)
- [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md)
- [`tabpanel`](Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md)
- [`treeitem`](Web-Accessibility-ARIA-Reference-Roles-treeitem_role--078754127f.md)

Avoid using [`button`](Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md), [`checkbox`](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md), [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md), [`link`](Web-Accessibility-ARIA-Reference-Roles-link_role--9278a06e16.md), [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md), [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md), [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md), [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md), [`progressbar`](Web-Accessibility-ARIA-Reference-Roles-progressbar_role--f20fc69dda.md), [`radio`](Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md), and [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md), which we've included for completeness. For most, semantic equivalents with accessible interactivity are available and supported. See the individual role documentation for more information.

#### Composite widget roles

- [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)
- [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md)
- [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md)
- [`tablist`](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md)
- [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md)
- [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md)

Avoid using [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md), [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md), and [`radiogroup`](Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md), which we've included for completeness. See the individual role documentation for more information.

Note that there is also a widget role (`role="widget"`), which is an abstract role and not in the widget role category.

### 3. Landmark roles

Landmark roles provide a way to identify the organization and structure of a web page. By classifying and labeling sections of a page, structural information conveyed visually through layout is represented programmatically. Screen readers use landmark roles to provide keyboard navigation to important sections of a page. Use these sparingly. Too many landmark roles create "noise" in screen readers, making it difficult to understand the overall layout of the page.

- [`banner`](Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md) (document [header](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md))
- [`complementary`](Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md) ([aside](../web-html/Web-HTML-Reference-Elements-aside--187f1b8086.md))
- [`contentinfo`](Web-Accessibility-ARIA-Reference-Roles-contentinfo_role--296d68e94b.md) (document [footer](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md))
- [`form`](Web-Accessibility-ARIA-Reference-Roles-form_role--f2aa68441a.md) ([form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md))
- [`main`](Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md) ([main](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md))
- [`navigation`](Web-Accessibility-ARIA-Reference-Roles-navigation_role--ed99706f45.md) ([nav](../web-html/Web-HTML-Reference-Elements-nav--d0fb363bf0.md))
- [`region`](Web-Accessibility-ARIA-Reference-Roles-region_role--d1ba4511b7.md) ([section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md))
- [`search`](Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md) ([search](../web-html/Web-HTML-Reference-Elements-search--efb38fa8a6.md))

### 4. Live region roles

Live Region roles are used to define elements with content that will be dynamically changed. Sighted users can see dynamic changes when they are visually noticeable. These roles help low vision and blind users know if content has been updated. Assistive technologies, like screen readers, can be made to announce dynamic content changes:

- [`alert`](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md)
- [`log`](Web-Accessibility-ARIA-Reference-Roles-log_role--fa8dda98ce.md)
- [`marquee`](Web-Accessibility-ARIA-Reference-Roles-marquee_role--63e7157469.md)
- [`status`](Web-Accessibility-ARIA-Reference-Roles-status_role--76e946c327.md)
- [`timer`](Web-Accessibility-ARIA-Reference-Roles-timer_role--8ed80c6609.md)

### 5. Window roles

Window roles define sub-windows to the main document window, within the same window, such as pop up modal dialogs:

- [`alertdialog`](Web-Accessibility-ARIA-Reference-Roles-alertdialog_role--2584cb4d60.md)
- [`dialog`](Web-Accessibility-ARIA-Reference-Roles-dialog_role--2be1b387e0.md)

### 6. Abstract roles

Abstract roles are only intended for use by browsers to help organize and streamline a document. They should not be used by developers writing HTML markup. Doing so will not result in any meaningful information being conveyed to assistive technologies or to users.

Avoid using [`command`](Web-Accessibility-ARIA-Reference-Roles-command_role--1157eff6d7.md), [`composite`](Web-Accessibility-ARIA-Reference-Roles-composite_role--344a14b002.md), [`input`](Web-Accessibility-ARIA-Reference-Roles-input_role--c0ad95fedc.md), [`landmark`](Web-Accessibility-ARIA-Reference-Roles-landmark_role--2b8003e1bc.md), [`range`](Web-Accessibility-ARIA-Reference-Roles-range_role--2b0938f863.md), [`roletype`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/roletype_role), [`section`](Web-Accessibility-ARIA-Reference-Roles-section_role--65cee9712d.md), [`sectionhead`](Web-Accessibility-ARIA-Reference-Roles-sectionhead_role--991bdd88fc.md), [`select`](Web-Accessibility-ARIA-Reference-Roles-select_role--f0ee2db130.md), [`structure`](Web-Accessibility-ARIA-Reference-Roles-structure_role--5e44ff103b.md), [`widget`](Web-Accessibility-ARIA-Reference-Roles-widget_role--31c27a50de.md), and [`window`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/window_role).

> [!NOTE]
> Don't use abstract roles in your sites and applications. They are for use by browsers. They are included for reference only.

> [!WARNING]
> "Abstract roles are used for the ontology. Authors **MUST NOT** use abstract roles in content." - The <abbr>WAI-ARIA</abbr> specification

## Roles defined on MDN

The following are the reference pages covering the WAI-ARIA roles discussed on <abbr>MDN</abbr>.

[MDN SubpagesWithSummaries](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles)

## See also

- [Using ARIA: Roles, States, and Properties](Web-Accessibility-ARIA-Guides-Techniques--2520a0a9d8.md)
- [ARIA states and properties](Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md)
