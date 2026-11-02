---
title: MDN — `rule-overlap` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-overlap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 69a8c3374bad09aa5c1a3451897c542431d1befbcbee97f759ff4c9b1ab58de6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 214
upstream_status:
- experimental
---

# MDN — `rule-overlap` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) · [`column-rule` CSS property](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md) · [`gap` CSS property](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) · [`grid-template-columns` CSS property](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) · [`list-style-type` CSS property](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-overlap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/rule-overlap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/rule-overlap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.rule-overlap`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-overlap)

The **`rule-overlap`** [CSS](Web-CSS--2f6ea8623d.md) property specifies which rule is painted on top when column rules and row rules intersect.

[MDN InteractiveExample — CSS Demo: rule-overlap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-overlap)

```css interactive-example-choice
rule-overlap: row-over-column;
```

```css interactive-example-choice
rule-overlap: column-over-row;
```

```html interactive-example
<section id="default-example">
  <div id="example-element">
    <i>A</i>
    <i>B</i>
    <i>C</i>
    <i>D</i>
    <i>E</i>
    <i>F</i>
    <i>G</i>
    <i>H</i>
    <i>I</i>
    <i>J</i>
    <i>K</i>
    <i>L</i>
    <i>M</i>
    <i>N</i>
    <i>O</i>
    <i>P</i>
    <i>Q</i>
    <i>R</i>
    <i>S</i>
    <i>T</i>
    <i>U</i>
    <i>V</i>
    <i>W</i>
    <i>X</i>
    <i>Y</i>
    <i>Z</i>
  </div>
</section>
```

```css interactive-example
#example-element {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  row-rule: solid thick orange;
  column-rule: solid thick purple;
}
#example-element i {
  padding: 5px;
}
```

## Syntax

```css
/* Keywords */
rule-overlap: row-over-column;
rule-overlap: column-over-row;

/* Global values */
rule-overlap: inherit;
rule-overlap: initial;
rule-overlap: revert;
rule-overlap: revert-layer;
rule-overlap: unset;
```

### Values

This property is specified as a single keyword from the following list:

- `row-over-column`
  - : Specifies that row rules are painted over column rules. This is the default value.
- `column-over-row`
  - : Specifies that column rules are painted over row rules.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-overlap)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-overlap)

## Examples

### Basic usage

In this example, we use the `rule-overlap` property to paint column rules on top of row rules.

#### HTML

We create a list of 75 items. Most of the HTML is hidden for brevity.

```html
<ul>
  <li>1</li>
  <li>2</li>
  ...
  <li>74</li>
  <li>75</li>
</ul>
```

```html hidden live-sample___basic
<ul>
  <li>1</li>
  <li>2</li>
  <li>3</li>
  <li>4</li>
  <li>5</li>
  <li>6</li>
  <li>7</li>
  <li>8</li>
  <li>9</li>
  <li>10</li>
  <li>11</li>
  <li>12</li>
  <li>13</li>
  <li>14</li>
  <li>15</li>
  <li>16</li>
  <li>17</li>
  <li>18</li>
  <li>19</li>
  <li>20</li>
  <li>21</li>
  <li>22</li>
  <li>23</li>
  <li>24</li>
  <li>25</li>
  <li>26</li>
  <li>27</li>
  <li>28</li>
  <li>29</li>
  <li>30</li>
  <li>31</li>
  <li>32</li>
  <li>33</li>
  <li>34</li>
  <li>35</li>
  <li>36</li>
  <li>37</li>
  <li>38</li>
  <li>39</li>
  <li>40</li>
  <li>41</li>
  <li>42</li>
  <li>43</li>
  <li>44</li>
  <li>45</li>
  <li>46</li>
  <li>47</li>
  <li>48</li>
  <li>49</li>
  <li>50</li>
  <li>51</li>
  <li>52</li>
  <li>53</li>
  <li>54</li>
  <li>55</li>
  <li>56</li>
  <li>57</li>
  <li>58</li>
  <li>59</li>
  <li>60</li>
  <li>61</li>
  <li>62</li>
  <li>63</li>
  <li>64</li>
  <li>65</li>
  <li>66</li>
  <li>67</li>
  <li>68</li>
  <li>69</li>
  <li>70</li>
  <li>71</li>
  <li>72</li>
  <li>73</li>
  <li>74</li>
  <li>75</li>
</ul>
<p>
  <label
    ><input type="checkbox" /> set to
    <code>rule-overlap: row-over-column;</code></label
  >
</p>
```

#### CSS

We define the unordered list as a 10-column grid container using the [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) property. We set [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) to an empty string to remove the bullets. We include a [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) of `20px` to provide enough room between the columns and rows to fit our `20px` solid column and row rules. Finally, we use the `rule-overlap` property to draw the column rules on top of the row rules.

```css live-sample___basic
ul {
  display: grid;
  grid-template-columns: repeat(10, 1fr);
  list-style-type: "";
  gap: 20px;

  row-rule: 20px solid palegoldenrod;
  column-rule: 20px solid olive;

  rule-overlap: column-over-row;
}
```

The rest of the CSS has been hidden for brevity.

```css hidden live-sample___basic
:has(:checked) ul {
  rule-overlap: row-over-column;
}
li {
  text-align: center;
  aspect-ratio: 1;
  line-height: 1.5em;
}
@layer no-support {
  @supports not (rule-overlap: row-over-column) {
    body::before {
      content: "Your browser doesn't support the rule-overlap property.";
      background-color: wheat;
      display: block;
      text-align: center;
      padding: 1rem 0;
    }
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-overlap)

Select the checkbox to toggle the value of the `rule-overlap` property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-overlap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rule-overlap)

## See also

- [rule-color](Web-CSS-Reference-Properties-rule-color--812e428170.md)
- [rule-width](Web-CSS-Reference-Properties-rule-width--c4751ddb34.md)
- [rule-style](Web-CSS-Reference-Properties-rule-style--8d52ab36b7.md)
- [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md) shorthand
- [row-rule](Web-CSS-Reference-Properties-row-rule--66d6bf476d.md) shorthand
- [rule-visibility-items](Web-CSS-Reference-Properties-rule-visibility-items--8e540a1228.md)
- [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) module
