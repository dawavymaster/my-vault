---
title: MDN — *_localized
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/*_localized
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 30d10e34721d7c2869712f459c6644b6bd3d8895078723c3c8f7ef64f9f582ea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 995
upstream_status:
- experimental
---

# MDN — *_localized

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Localize an app manifest](Web-Progressive_web_apps-How_to-Localize_an_app_manifest--0324c5ec06.md) · [icons](Web-Progressive_web_apps-Manifest-Reference-icons--c397673fbb.md) · [name](Web-Progressive_web_apps-Manifest-Reference-name--9744cd97bc.md) · [short_name](Web-Progressive_web_apps-Manifest-Reference-short_name--5b7aa564db.md) · [shortcuts](Web-Progressive_web_apps-Manifest-Reference-shortcuts--622c672f70.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/*_localized) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/_star__localized/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/_star__localized/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-manifest-member`
- browser-compat: `manifests.webapp.localized_members`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/*_localized)

The `_localized` suffix is added to manifest members to create localized variants of those members. The browser will use the variant that best suits the user based on their browser language settings.

## Syntax

```json-nolint
/* Localized text values */
"member_localized": {
  "lang1": text_l10n,
  "lang2": text_l10n,
  "langN": text_l10n,
}

/* Localized icon resources */
"member_localized": {
  "lang1": icon_l10n,
  "lang2": icon_l10n,
  "langN": icon_l10n,
}
```

### Values

- `member_localized`
  - : An object specifying localized member variants. For example, `name_localized` would specify localized variants for the [`name`](Web-Progressive_web_apps-Manifest-Reference-name--9744cd97bc.md) field.
    - `lang1` ... `lang2` ... `langN`
      - : Each object contains one or more properties with keys equal to a [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag) representing a language to provide a variant for. The property values can be one of two types:
        - `text_l10n`
          - : An object or a string containing a text localization; see [text localization](#text_localization).
        - `icon_l10n`
          - : An array of objects containing references to localized icon resources; see [icon localization](#icon_localization).

#### Text localization

When the localized variant provides a localization of a text value, the property values can be objects or strings.

The object representation can have the following properties:

- `value`
  - : A string containing the localized text.
- `dir` *[optional]*
  - : A string representing the text direction of the localized text. Valid values of `dir` are:
    - `auto`
      - : The default. Specifies that the text direction is unknown. The direction will be inferred from the browser's language settings.
    - `ltr`
      - : Specifies a left-to-right text direction.
    - `rtl`
      - : Specifies a right-to-left text direction.
- `lang` *[optional]*
  - : A string containing a BCP 47 language tag representing a locale for the localized text.

In most cases, the shorthand string representation can be used, which contains the localized text `value`. The object form is only needed in cases where you want to specify a different text direction to the default browser language, or the localized text needs to be presented in a different language from the user's locale.

#### Icon localization

The `icons_localized` member object property values are arrays containing one or more objects representing localized icon choices.

Each object contains the same properties as the non-localized [`icons`](Web-Progressive_web_apps-Manifest-Reference-icons--c397673fbb.md) member: `src`, `sizes`, `type`, and `purpose`.

#### Shortcut localization

The [`shortcuts`](Web-Progressive_web_apps-Manifest-Reference-shortcuts--622c672f70.md) member can be localized, but this is not done by specifying a `shortcuts_localized` member. Instead, you provide `*_localized` versions of the `name`, `short_name`, `description`, and [`icons`](Web-Progressive_web_apps-Manifest-Reference-icons--c397673fbb.md) members nested inside the `shortcut` member.

## Description

The `_localized` suffix is used to create localized manifests.

You can add the `_localized` suffix to a supporting manifest member to create localized variants of that member. The browser will use the variant that best suits the user based on their browser language settings. Each property of a localized variant has a key equal to a BCP47 language tag representing the locale language, and a value that represents the localized variant.

If one of the keys matches the user's browser language setting, that variant will be used. If not, the non-prefixed manifest member value will be used.

> [!NOTE]
> In cases where multiple related language variants are specified, the browser matches more granular language tags first, before falling back to more general tags. For example, if the user's browser language is set to `fr-CA`, it'll look for a variant with the `fr-CA` language tag first, then fall back to an `fr` variant if `fr-CA` is not available. If neither are available, it will fall back to the non-localized value. See [Localize an app manifest](Web-Progressive_web_apps-How_to-Localize_an_app_manifest--0324c5ec06.md) for an example.

Members for which localized variants are supported (both at the manifest top level, and inside the [`shortcuts`](Web-Progressive_web_apps-Manifest-Reference-shortcuts--622c672f70.md) member):

- [`name`](Web-Progressive_web_apps-Manifest-Reference-name--9744cd97bc.md)
- [`short_name`](Web-Progressive_web_apps-Manifest-Reference-short_name--5b7aa564db.md)
- [`description`](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/description)
- [`icons`](Web-Progressive_web_apps-Manifest-Reference-icons--c397673fbb.md)

### Localized text

Localized text field properties have values equal to objects or strings; the string form is by the far the most common.

For example:

```json
{
  ...
  "name": "The SuperSausage sausage app",
  "name_localized": {
    "fr": "L'application de saucisse SuperSausage",
    "de": "Die SuperWurst-App",
    "ur":  "سپر ساسیج ساسیج ایپ",
    "ja": "スーパーソーセージのソーセージアプリ"
  }
  ...
}
```

If the user has their browser language set to `fr`, `de`, `ur`, or `ja`, the browser will use the appropriate name found in the `name_localized` member for that language as the app's `name`. If not, the browser will use the name found in the `name` member.

Sometimes you will want to specify a different `lang` value inside a localized variant to the actual language of that variant. For example:

```json
}
  ...
  "short_name": "SuperSausage",
  "short_name_localized": {
    "fr": {
      "lang": "en-US",
      "value": "Sausage Super"
    },
    "de": "SuperWurst",
    "ur": "سپر ساسیج",
    "ja": "スーパーソーセージ"
  },
  ...
}
```

In this case, our French audience knows our app by a variant of the English brand name — "Sausage Super" — and we want to specify that this should be handled as English rather than French (for example, for the purposes of pronunciation). This is done by specifying a `lang` value of `en-US` inside the variant.

### Localized icons

A localized `icons` set consists of an object containing multiple arrays, each one containing objects representing the icon choices for a different locale:

```json
{
  "icons": [
    {
      "src": "./icons/icon-128.png",
      "sizes": "128x128",
      "type": "image/png"
    }
  ],
  "icons_localized": {
    "de": [
      {
        "src": "./icons/localized_icons/de/icon-128.png",
        "sizes": "128x128",
        "type": "image/png"
      }
    ],
    "ar": [
      {
        "src": "./icons/localized_icons/ar/icon-128.png",
        "sizes": "128x128",
        "type": "image/png"
      }
    ],
    "fr": [
      {
        "src": "./icons/localized_icons/fr/icon-128.png",
        "sizes": "128x128",
        "type": "image/png"
      }
    ]
  }
}
```

If the user has their browser language set to `de`, `ar`, or `fr`, an appropriate entry from the `icons_localized` member will be used. If not, the icon referenced in the `icons` member will be used.

Each localized icons array is treated as completely independent from all the others. If an icons variant matches the user's browser language setting, only icons from within that variant will be chosen for that user. For example, if you have 20 icons specified inside `icons`, and only one icon specified inside `icons_localized.fr`, users with `fr` set as their browser's language will only ever see one icon used everywhere. The browser won't look inside the `icons` array for more suitable sizes.

### Localized shortcuts

Localized shortcut sub-members are provided inside the `shortcuts` member.

For example:

```json
"shortcuts": [
  {
    "name": "Open dashboard",
    "name_localized": {
      "en": "Open dashboard",
      "de": "Dashboard öffnen",
      "ar": "فتح لوحة المعلومات"
    },
    "short_name": "Dashboard",
    "short_name_localized": {
      "en": "Dashboard",
      "de": "Dashboard",
      "ar": "لوحة"
    },
    "description": "Go to your dashboard.",
    "description_localized": {
      "en": "Go to your dashboard.",
      "de": "Zum Dashboard wechseln.",
      "ar": "انتقل إلى لوحتك."
    },
    "url": "./dashboard",
    "icons": [
      { "src": "./icons/shortcut-dashboard.png", "sizes": "96x96", "type": "image/png", "purpose": "any" }
    ],
    "icons_localized": {
      "en": [
        { "src": "./icons/icon-128.png", "sizes": "128x128", "type": "image/png", "purpose": "any" }
      ],
      "de": [
        { "src": "./icons/localized_icons/de/Iconka-Meow-Cat-purr.128.png", "sizes": "128x128", "type": "image/png", "purpose": "any" }
      ],
      "ar": [
        { "src": "./icons/localized_icons/ar/black_cat-128.png", "sizes": "128x128", "type": "image/png", "purpose": "any" }
      ]
    }
  }
],
```

## Examples

For examples, check out;

- The [PWA manifest localization demo](https://microsoftedge.github.io/Demos/pwa-manifest-localization/) app ([see source code](https://github.com/MicrosoftEdge/Demos/tree/main/pwa-manifest-localization/)).
- Our [Localize an app manifest](Web-Progressive_web_apps-How_to-Localize_an_app_manifest--0324c5ec06.md) How to guide.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/*_localized)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/*_localized)

## See also

- [Localize an app manifest](Web-Progressive_web_apps-How_to-Localize_an_app_manifest--0324c5ec06.md)
- [Localization support for web app manifests](https://developer.chrome.com/blog/manifest-localization) on developer.chrome.com (2026)
