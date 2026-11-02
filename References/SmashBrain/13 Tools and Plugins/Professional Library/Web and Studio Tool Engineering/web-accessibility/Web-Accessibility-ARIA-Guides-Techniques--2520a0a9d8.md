---
title: 'MDN — Using ARIA: Roles, states, and properties'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Techniques
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8d30f56304867b0ab88ba7d12e4a3474a16ea2cff1c7982972aa3ca3d780342b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1494
---

# MDN — Using ARIA: Roles, states, and properties

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-activedescendant attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) · [ARIA: aria-atomic attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md) · [ARIA: aria-autocomplete attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-autocomplete--16b07f7fec.md) · [ARIA: aria-busy attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-busy--5763d80611.md) · [ARIA: aria-checked attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) · [ARIA: aria-colcount attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Techniques) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/guides/techniques/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/guides/techniques/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

ARIA defines semantics that can be applied to elements, with these divided into **roles** (defining a type of user interface element) and **states** and **properties** that are supported by a role. Authors must assign an ARIA role and the appropriate states and properties to an element during its life-cycle, unless the element already has appropriate ARIA semantics (via use of an appropriate HTML element). Addition of ARIA semantics only exposes extra information to a browser's accessibility API, and does not affect a page's DOM.

## Roles

### Widget roles

- [`button`](Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md)
- [`checkbox`](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md)
- [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
- [`link`](Web-Accessibility-ARIA-Reference-Roles-link_role--9278a06e16.md)
- [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md)
- [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md)
- [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md)
- [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md)
- [`progressbar`](Web-Accessibility-ARIA-Reference-Roles-progressbar_role--f20fc69dda.md)
- [`radio`](Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md)
- [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md)
- [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md)
- [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md) (when focusable)
- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)
- [`switch`](Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md)
- [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md)
- [`tabpanel`](Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md)
- [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md)
- [`treeitem`](Web-Accessibility-ARIA-Reference-Roles-treeitem_role--078754127f.md)

### Composite roles

The techniques below describe each composite role as well as their required and optional child roles.

- [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)
- [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) (including [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md), [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md), [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md), [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md) roles)
- [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md) (including [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md) role)
- [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md)
- [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md)
- [`radiogroup`](Web-Accessibility-ARIA-Reference-Roles-radiogroup_role--bfd82541fa.md) (see [`radio` role](Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md))
- [`tablist`](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md) (including [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) and [`tabpanel`](Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md) roles)
- [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md)
- [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md)

### Document structure roles

- [`application`](Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md)
- [`article`](Web-Accessibility-ARIA-Reference-Roles-article_role--5bf4418c02.md)
- [`cell`](Web-Accessibility-ARIA-Reference-Roles-cell_role--950e3274a5.md)
- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`definition`](Web-Accessibility-ARIA-Reference-Roles-definition_role--5b71a35241.md)
- [`directory`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/directory_role)
- [`document`](Web-Accessibility-ARIA-Reference-Roles-document_role--afcefd73d0.md)
- [`feed`](Web-Accessibility-ARIA-Reference-Roles-feed_role--9c6266a184.md)
- [`figure`](Web-Accessibility-ARIA-Reference-Roles-figure_role--0dfe2c19e1.md)
- [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md)
- [`heading`](Web-Accessibility-ARIA-Reference-Roles-heading_role--4d9b789773.md)
- [`img`](Web-Accessibility-ARIA-Reference-Roles-img_role--01698c8f02.md)
- [`list`](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md)
- [`listitem`](Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md)
- [`math`](Web-Accessibility-ARIA-Reference-Roles-math_role--df7a78150f.md)
- [`none`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role)
- [`note`](Web-Accessibility-ARIA-Reference-Roles-note_role--cef3ea0f31.md)
- [`presentation`](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md)
- [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
- [`rowgroup`](Web-Accessibility-ARIA-Reference-Roles-rowgroup_role--5d4de7abf7.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)
- [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md)
- [`table`](Web-Accessibility-ARIA-Reference-Roles-table_role--996ec572ff.md)
- [`term`](Web-Accessibility-ARIA-Reference-Roles-term_role--5953c0de4d.md)
- [`toolbar`](Web-Accessibility-ARIA-Reference-Roles-toolbar_role--a7c3f46f37.md)
- [`tooltip`](Web-Accessibility-ARIA-Reference-Roles-tooltip_role--c24ba6caf9.md)

### Landmark roles

- [`banner`](Web-Accessibility-ARIA-Reference-Roles-banner_role--f40d1c351f.md)
- [`complementary`](Web-Accessibility-ARIA-Reference-Roles-complementary_role--c1004b4e77.md)
- [`contentinfo`](Web-Accessibility-ARIA-Reference-Roles-contentinfo_role--296d68e94b.md)
- [`form`](Web-Accessibility-ARIA-Reference-Roles-form_role--f2aa68441a.md)
- [`main`](Web-Accessibility-ARIA-Reference-Roles-main_role--db447549e8.md)
- [`navigation`](Web-Accessibility-ARIA-Reference-Roles-navigation_role--ed99706f45.md)
- [`region`](Web-Accessibility-ARIA-Reference-Roles-region_role--d1ba4511b7.md)
- [`search`](Web-Accessibility-ARIA-Reference-Roles-search_role--8e8d5cb456.md)

### Live Region Roles

- [`alert`](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md)
- [`log`](Web-Accessibility-ARIA-Reference-Roles-log_role--fa8dda98ce.md)
- [`marquee`](Web-Accessibility-ARIA-Reference-Roles-marquee_role--63e7157469.md)
- [`status`](Web-Accessibility-ARIA-Reference-Roles-status_role--76e946c327.md)
- [`timer`](Web-Accessibility-ARIA-Reference-Roles-timer_role--8ed80c6609.md)

### Window Roles

- [`alertdialog`](Web-Accessibility-ARIA-Reference-Roles-alertdialog_role--2584cb4d60.md)
- [`dialog`](Web-Accessibility-ARIA-Reference-Roles-dialog_role--2be1b387e0.md)

## States and properties

### Widget attributes

- [`aria-autocomplete`](Web-Accessibility-ARIA-Reference-Attributes-aria-autocomplete--16b07f7fec.md)
- [`aria-checked`](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md)
- [`aria-current`](Web-Accessibility-ARIA-Reference-Attributes-aria-current--61596e31e2.md)
- [`aria-disabled`](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md)
- [`aria-errormessage`](Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md)
- [`aria-expanded`](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md)
- [`aria-haspopup`](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md)
- [`aria-hidden`](Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md)
- [`aria-invalid`](Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md)
- [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)
- [`aria-level`](Web-Accessibility-ARIA-Reference-Attributes-aria-level--9c26ef0473.md)
- [`aria-modal`](Web-Accessibility-ARIA-Reference-Attributes-aria-modal--86b8778325.md)
- [`aria-multiline`](Web-Accessibility-ARIA-Reference-Attributes-aria-multiline--deeed92077.md)
- [`aria-multiselectable`](Web-Accessibility-ARIA-Reference-Attributes-aria-multiselectable--745dea71ae.md)
- [`aria-orientation`](Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md)
- [`aria-placeholder`](Web-Accessibility-ARIA-Reference-Attributes-aria-placeholder--899f76582d.md)
- [`aria-pressed`](Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md)
- [`aria-readonly`](Web-Accessibility-ARIA-Reference-Attributes-aria-readonly--7bc5c05aac.md)
- [`aria-required`](Web-Accessibility-ARIA-Reference-Attributes-aria-required--0c20288172.md)
- [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md)
- [`aria-sort`](Web-Accessibility-ARIA-Reference-Attributes-aria-sort--75bff3d5aa.md)
- [`aria-valuemax`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md)
- [`aria-valuemin`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md)
- [`aria-valuenow`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md)
- [`aria-valuetext`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuetext--91edb11ff2.md)

### Live region attributes

- [`aria-live`](Web-Accessibility-ARIA-Reference-Attributes-aria-live--1228b97892.md)
- [`aria-relevant`](Web-Accessibility-ARIA-Reference-Attributes-aria-relevant--a2276de150.md)
- [`aria-atomic`](Web-Accessibility-ARIA-Reference-Attributes-aria-atomic--3f0b93a7eb.md)
- [`aria-busy`](Web-Accessibility-ARIA-Reference-Attributes-aria-busy--5763d80611.md)

### Drag &amp; drop attributes

- [`aria-dropeffect`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-dropeffect) *[deprecated]*
- [`aria-grabbed`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-grabbed) *[deprecated]*

### Relationship attributes

- [`aria-activedescendant`](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md)
- [`aria-colcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-colcount--c923bfa27b.md)
- [`aria-colindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-colindex--f51cac98fe.md)
- [`aria-colspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-colspan--69c2d62d9f.md)
- [`aria-controls`](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md)
- [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md)
- [`aria-details`](Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md)
- [`aria-errormessage`](Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md)
- [`aria-flowto`](Web-Accessibility-ARIA-Reference-Attributes-aria-flowto--21831ba161.md)
- [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)
- [`aria-owns`](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md)
- [`aria-posinset`](Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md)
- [`aria-rowcount`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowcount--952aad8895.md)
- [`aria-rowindex`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowindex--55ce69b968.md)
- [`aria-rowspan`](Web-Accessibility-ARIA-Reference-Attributes-aria-rowspan--ddc24ac108.md)
- [`aria-setsize`](Web-Accessibility-ARIA-Reference-Attributes-aria-setsize--6561efd702.md)

### MicrosoftEdge-specific properties

- `x-ms-aria-flowfrom` [Upstream template: Non-standard_Inline]
