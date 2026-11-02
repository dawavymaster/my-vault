---
title: 'MDN — Introduction to CSS syntax: declarations, rulesets, and statements'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/Introduction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 19674b08997b71e923a33c7baa507707b0b51a6cb78cdcdebfd564497153d95e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1312
---

# MDN — Introduction to CSS syntax: declarations, rulesets, and statements

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Handling conflicts](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md) · [Introduction to the CSS cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/Introduction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/syntax/introduction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/syntax/introduction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The basic goal of the Cascading Stylesheet ([CSS](Web-CSS--2f6ea8623d.md)) language is to allow a browser engine to paint elements of the page with specific features, like colors, positioning, or decorations. The _CSS syntax_ reflects this goal and its basic building blocks are:

- The **property** which is an identifier, that is a human-readable _name_, that defines which feature is considered.
- The **value** which describe how the feature must be handled by the engine. Each property has a set of valid values, defined by a formal grammar, as well as a semantic meaning, implemented by the browser engine.

## CSS declarations

Setting CSS properties to specific values is the core function of the CSS language. A property and value pair is called a **declaration**, and any CSS engine calculates which declarations apply to every single element of a page in order to appropriately lay it out, and to style it.

Both properties and values are case-insensitive by default in CSS. The pair is separated by a colon, `:` (U+003A COLON), and white spaces before, between, and after properties and values, but not necessarily inside, are ignored.

[Source image: A css declaration is a property value pair, with a colon separating the two entities and a semi-colon closing the declaration.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/Introduction/css_syntax_-_declaration.png)

There are [hundreds of different properties](Web-CSS-Reference--80e800cf7b.md) in CSS and a practically endless number of different values. Not all pairs of properties and values are allowed and each property defines what are the valid values. When a value is not valid for a given property, the declaration is deemed _invalid_ and is wholly ignored by the CSS engine.

## CSS declaration blocks

Declarations are grouped in **blocks**, that is in a structure delimited by an opening brace, `{` (U+007B LEFT CURLY BRACKET), and a closing one, `}` (U+007D RIGHT CURLY BRACKET). Blocks sometimes can be nested, so opening and closing braces must be matched.

[Source image: Two braces delimit the start and end of a CSS block, with css content or no content between the braces.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/Introduction/css_syntax_-_block.png)

Such blocks are naturally called **declaration blocks** and declarations inside them are separated by a semicolon, `;` (U+003B SEMICOLON). A declaration block may be empty, that is containing null declaration. White spaces around declarations are ignored. The last declaration of a block doesn't need to be terminated by a semicolon, though it is often considered _good style_ to do it as it prevents forgetting to add it when extending the block with another declaration.

A CSS declaration block is visualized in the diagram below.

[Source image: Within a CSS block, encompassed in braces, semicolons separate declarations, with the final semicolon being optional but recommended as good practice.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/Introduction/declaration-block.png)

> [!NOTE]
> The content of a CSS declaration block, that is a list of semicolon-separated declarations, without the initial and closing braces, can be put inside an HTML [`style`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style) attribute.

## CSS rulesets

If style sheets could only apply a declaration to each element of a Web page, they would be pretty useless. The real goal is to apply different declarations to different parts of the document.

CSS allows this by associating conditions with declarations blocks. Each (valid) declaration block is preceded by one or more comma-separated [**selectors**](Web-CSS-Guides-Selectors--7e03e72fb3.md), which are conditions selecting some elements of the page. A [selector list](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md) and an associated declarations block, together, are called a **ruleset**, or often a **rule**.

A CSS ruleset (or rule) is visualized in the diagram below.

[Source image: A group of comma-separated selectors precedes the brace-delimited declaration block, which contains multiple declarations ending in semicolons.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/Introduction/ruleset.png)

As an element of the page may be matched by several selectors, and therefore by several rules potentially containing a given property several times, with different values, the CSS standard defines which one has precedence over the other and must be applied: this is called the cascade algorithm (see [Handling conflicts](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md)).

> [!NOTE]
> It is important to note that even if a ruleset characterized by a group of selectors is a kind of shorthand replacing rulesets with a single selector each, this doesn't apply to the validity of the ruleset itself.
>
> This leads to an important consequence: if one single basic selector is invalid, like when using an unknown pseudo-element or pseudo-class, the whole _selector_ is invalid and therefore the entire rule is ignored (as invalid too).

## CSS statements

Rulesets are the main building blocks of a style sheet, which often consists of only a big list of them. But there is other information that a Web author wants to convey in the style sheet, like the character set, other external style sheets to import, font face or list counter descriptions and many more. It will use other and specific kinds of statements to do that.

A **statement** is a building block that begins with any non-space characters and ends at the first closing brace or semicolon (outside a string, non-escaped and not included into another {}, () or \[] pair).

[Source image: A Venn diagram of statements noting all rulesets are nested statements, while some at-rules are nested statements but most aren't. Anything that is not an at-rule or nested is invalid.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Syntax/Introduction/css_syntax_-_statements_venn_diag.png)

There are two kinds of statements:

- **Rulesets** (or _rules_) that, as seen, associate a collection of CSS declarations to a condition described by a [selector](Web-CSS-Guides-Selectors--7e03e72fb3.md).
- **At-rules** that start with an at sign, `@` (U+0040 COMMERCIAL AT), followed by an identifier and then continuing up to the end of the statement, that is up to the next semicolon (;) outside of a block, or the end of the next block. Each type of [at-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md), defined by the identifier, may have its own internal syntax, and semantics of course. They are used to convey meta-data information (like [@layer](Web-CSS-Reference-At-rules--layer--f3dc42e736.md) or [@import](Web-CSS-Reference-At-rules--import--95293e565f.md)), conditional information (like [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) or [@document](https://developer.mozilla.org/en-US/docs/Web/CSS/@document)), or descriptive information (like [@font-face](Web-CSS-Reference-At-rules--font-face--05d0f97d61.md)).

Any statement which isn't a ruleset or an at-rule is invalid and ignored.

### Nested statements

There is another group of statements – the **nested statements**. These are statements that can be used in a specific subset of at-rules – the _conditional group rules_. These statements only apply if a specific condition is matched: the `@media` at-rule content is applied only if the device on which the browser runs matches the expressed condition; the `@document` at-rule content is applied only if the current page matches some conditions, and so on. In CSS1 and CSS2.1, only _rulesets_ could be used inside conditional group rules. That was very restrictive and this restriction was lifted in [_CSS Conditionals Level 3_](Web-CSS-Guides-Conditional_rules--99d1fddca4.md). Now, though still experimental and not supported by every browser, conditional group rules can contain a wider range of content: rulesets but also some, but not all, at-rules.

## See also

- [CSS syntax](Web-CSS-Guides-Syntax--364bd38e93.md) module
- [Selectors and combinators](Web-CSS-Guides-Selectors-Selectors_and_combinators--a61fcb71e4.md)
- [Selector structure](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md)
- [Error handling](Web-CSS-Guides-Syntax-Error_handling--fdbab564ee.md)
- [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)
- [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md)
- [Cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md)
- [Value definition syntax](Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)
- Values
  - [Initial values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
  - [Computed values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
  - [Used values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
  - [Actual values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)
- [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md)
