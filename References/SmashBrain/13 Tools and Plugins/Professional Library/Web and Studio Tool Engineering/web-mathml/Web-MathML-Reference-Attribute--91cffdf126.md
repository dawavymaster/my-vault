---
title: MDN — MathML attributes
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Attribute
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd46702eca18bd8abcd667c980010e514e703fe3d2775a37ad7b52c1c3a122fd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1907
---

# MDN — MathML attributes

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`background-color` CSS property](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`color` CSS property](../web-css/Web-CSS-Reference-Properties-color--f108db4a3a.md) · [`font-family` CSS property](../web-css/Web-CSS-Reference-Properties-font-family--7918a8cf5e.md) · [`font-size` CSS property](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) · [`font-style` CSS property](../web-css/Web-CSS-Reference-Properties-font-style--8b1bdf4ca1.md) · [`font-weight` CSS property](../web-css/Web-CSS-Reference-Properties-font-weight--d4108eda1d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Attribute) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/attribute/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/mathml/reference/attribute/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

This is an alphabetical list of MathML attributes. More details for each attribute are available on relevant [MathML element pages](Web-MathML-Reference-Element--5883207740.md) and on the [global attributes page](Web-MathML-Reference-Global_attributes--5dcc37c8c6.md). The [values](Web-MathML-Reference-Values--a85f3c707a.md) page also describes some notes on common values used by MathML attributes.

> [!NOTE]
> As explained on the main [MathML](Web-MathML--414559e9bd.md) page, MDN uses [MathML Core](https://w3c.github.io/mathml-core/) as a reference specification. However, legacy features that are still implemented by some browsers are also documented. You can find further details for these and other features in [MathML 4](https://w3c.github.io/mathml/).

<table class="standard-table">
  <thead>
    <tr>
      <th>Name</th>
      <th>Elements accepting attribute</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>accent</code></td>
      <td>
        [mo](Web-MathML-Reference-Element-mo--cc8418bafa.md)
      </td>
      <td>
         A <a href="Web-MathML-Reference-Values--a85f3c707a.md"><code>&lt;boolean&gt;</code></a> indicating whether the operator should be treated as an accent when used as an under- or over-script.
      </td>
    </tr>
    <tr>
      <td><code>accent</code></td>
      <td>
        [mover](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mover),
        [munderover](Web-MathML-Reference-Element-munderover--7b5406bc5a.md)
      </td>
      <td>
         A <a href="Web-MathML-Reference-Values--a85f3c707a.md"><code>&lt;boolean&gt;</code></a> indicating whether the under script should be treated as an accent.
      </td>
    </tr>
    <tr>
      <td><code>accentunder</code></td>
      <td>
        [munder](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/munder),
        [munderover](Web-MathML-Reference-Element-munderover--7b5406bc5a.md)
      </td>
      <td>
         A <a href="Web-MathML-Reference-Values--a85f3c707a.md"><code>&lt;boolean&gt;</code></a> indicating whether the over script should be treated as an accent.
      </td>
    </tr>
    <tr>
      <td><code>actiontype</code> *[deprecated]*</td>
      <td>[maction](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/maction)</td>
      <td>A string value specifying the action happening for this element.</td>
    </tr>
    <tr>
      <td><code>align</code></td>
      <td>
        [mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md)
      </td>
      <td>
        Specifies vertical alignment of the table with respect to its environment.
      </td>
    </tr>
    <tr>
      <td><code>background</code> *[deprecated]*</td>
      <td>[mstyle](Web-MathML-Reference-Element-mstyle--7f55a141aa.md)</td>
      <td>
        Use CSS <a href="../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md"><code>background-color</code></a> instead.
      </td>
    </tr>
    <tr>
      <td><code>close</code>  *[deprecated]*</td>
      <td>[mfenced](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mfenced)</td>
      <td>A string for the closing delimiter.</td>
    </tr>
    <tr>
      <td><code>color</code> *[deprecated]*</td>
      <td>[mstyle](Web-MathML-Reference-Element-mstyle--7f55a141aa.md)</td>
      <td>
        Use CSS <a href="../web-css/Web-CSS-Reference-Properties-color--f108db4a3a.md"><code>color</code></a> instead.
      </td>
    </tr>
    <tr>
      <td><code>columnalign</code></td>
      <td>
        [mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md),
        [mtd](Web-MathML-Reference-Element-mtd--842a33b725.md),
        [mtr](Web-MathML-Reference-Element-mtr--d87ab55d93.md)
      </td>
      <td>Specifies the horizontal alignment of table cells.</td>
    </tr>
    <tr>
      <td><code>columnlines</code></td>
      <td>[mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md)</td>
      <td>Specifies table column borders.</td>
    </tr>
    <tr>
      <td><code>columnspacing</code></td>
      <td>[mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md)</td>
      <td>Specifies the space between table columns.</td>
    </tr>
    <tr>
      <td><code>columnspan</code></td>
      <td>[mtd](Web-MathML-Reference-Element-mtd--842a33b725.md)</td>
      <td>
        A non-negative integer value that indicates over how many table columns
        the cell extends.
      </td>
    </tr>
    <tr>
      <td><code>denomalign</code> *[deprecated]*</td>
      <td>[mfrac](Web-MathML-Reference-Element-mfrac--baa249641d.md)</td>
      <td>The alignment of the denominator under the fraction.</td>
    </tr>
    <tr>
      <td><code>depth</code></td>
      <td>[mpadded](Web-MathML-Reference-Element-mpadded--d1528c2c61.md)</td>
      <td>
       A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the desired depth (below the baseline).
      </td>
    </tr>
    <tr>
      <td><code>dir</code></td>
      <td>
        <a href="Web-MathML-Reference-Global_attributes--5dcc37c8c6.md">All MathML elements</a>
      </td>
      <td>
        The text direction. Possible values are either <code>ltr</code> (left to right) or
        <code>rtl</code> (right to left).
      </td>
    </tr>
    <tr>
      <td><code>display</code></td>
      <td>[math](Web-MathML-Reference-Element-math--38be113c29.md)</td>
      <td>
        Specifies the rendering mode. The values <code>block</code> and
        <code>inline</code> are allowed.
      </td>
    </tr>
    <tr>
      <td><code>displaystyle</code></td>
      <td><a href="Web-MathML-Reference-Global_attributes--5dcc37c8c6.md">All MathML elements</a></td>
      <td>
        <p>
        A <a href="Web-MathML-Reference-Values--a85f3c707a.md"><code>&lt;boolean&gt;</code></a> specifying whether to set the
        <a href="https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/math-style">math-style</a>
        to <code>normal</code> (if true) or <code>compact</code> (otherwise).
        </p>
      </td>
    </tr>
    <tr>
      <td><code>fence</code></td>
      <td>[mo](Web-MathML-Reference-Element-mo--cc8418bafa.md)</td>
      <td>
        A <a href="Web-MathML-Reference-Values--a85f3c707a.md"><code>&lt;boolean&gt;</code></a> specifying whether the operator is a fence (such as
        parentheses). There is no visual effect for this attribute.
      </td>
    </tr>
    <tr>
      <td><code>fontfamily</code> *[deprecated]*</td>
      <td>[mstyle](Web-MathML-Reference-Element-mstyle--7f55a141aa.md)</td>
      <td>
        Use CSS <a href="../web-css/Web-CSS-Reference-Properties-font-family--7918a8cf5e.md"><code>font-family</code></a> instead.
      </td>
    </tr>
    <tr>
      <td><code>fontsize</code> *[deprecated]*</td>
      <td>[mstyle](Web-MathML-Reference-Element-mstyle--7f55a141aa.md)</td>
      <td>
        Use CSS <a href="../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md"><code>font-size</code></a> instead.
      </td>
    </tr>
    <tr>
      <td><code>fontstyle</code> *[deprecated]*</td>
      <td>[mstyle](Web-MathML-Reference-Element-mstyle--7f55a141aa.md)</td>
      <td>
        Use CSS <a href="../web-css/Web-CSS-Reference-Properties-font-style--8b1bdf4ca1.md"><code>font-style</code></a> instead.
      </td>
    </tr>
    <tr>
      <td><code>fontweight</code> *[deprecated]*</td>
      <td>[mstyle](Web-MathML-Reference-Element-mstyle--7f55a141aa.md)</td>
      <td>
        Use CSS <a href="../web-css/Web-CSS-Reference-Properties-font-weight--d4108eda1d.md"><code>font-weight</code></a> instead.
      </td>
    </tr>
    <tr>
      <td><code>frame</code></td>
      <td>[mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md)</td>
      <td>
        Specifies borders of an entire [mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md).
        Possible values are: <code>none</code> (default), <code>solid</code> and
        <code>dashed</code>.
      </td>
    </tr>
    <tr>
      <td><code>framespacing</code></td>
      <td>[mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md)</td>
      <td>
        Specifies additional space added between the table and
        <code>frame</code>.
      </td>
    </tr>
    <tr>
      <td><code>height</code></td>
      <td>
        [mpadded](Web-MathML-Reference-Element-mpadded--d1528c2c61.md),
        [mspace](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mspace)
      </td>
      <td>
        A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the desired height (above the baseline).
      </td>
    </tr>
    <tr>
      <td><code>href</code></td>
      <td><a href="Web-MathML-Reference-Global_attributes--5dcc37c8c6.md">All MathML elements</a></td>
      <td>Used to set a hyperlink to a specified URI.</td>
    </tr>
    <tr>
      <td><code>id</code></td>
      <td><a href="Web-MathML-Reference-Global_attributes--5dcc37c8c6.md">All MathML elements</a></td>
      <td>Sets up a unique identifier associated with the element.</td>
    </tr>
    <tr>
      <td><code>linethickness</code></td>
      <td>[mfrac](Web-MathML-Reference-Element-mfrac--baa249641d.md)</td>
      <td>A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the thickness of the horizontal fraction line.</td>
    </tr>
    <tr>
      <td><code>lspace</code></td>
      <td>
        [mo](Web-MathML-Reference-Element-mo--cc8418bafa.md)
      </td>
      <td>
        A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating amount of space before the operator.
      </td>
    </tr>
    <tr>
      <td><code>lspace</code></td>
      <td>
        [mpadded](Web-MathML-Reference-Element-mpadded--d1528c2c61.md)
      </td>
      <td>
        A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the horizontal location of the positioning point of the child content with respect to the positioning point of the element.
      </td>
    </tr>
    <tr>
      <td><code>lquote</code> *[deprecated]*</td>
      <td>[ms](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/ms)</td>
      <td>
        The opening quote to enclose the content. The default value is <code>&amp;quot;</code>.
      </td>
    </tr>
    <tr>
      <td><code>mathbackground</code></td>
      <td><a href="Web-MathML-Reference-Global_attributes--5dcc37c8c6.md">All MathML elements</a></td>
      <td>
        A <a href="../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md">background-color</a> for the element.
      </td>
    </tr>
    <tr>
      <td><code>mathcolor</code></td>
      <td><a href="Web-MathML-Reference-Global_attributes--5dcc37c8c6.md">All MathML elements</a></td>
      <td>
        A <a href="../web-css/Web-CSS-Reference-Properties-color--f108db4a3a.md">color</a> for the element.
      </td>
    </tr>
    <tr>
      <td><code>mathsize</code></td>
      <td><a href="Web-MathML-Reference-Global_attributes--5dcc37c8c6.md">All MathML elements</a></td>
      <td>
        A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) used as a <a href="../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md"><code>font-size</code></a> for the element.
      </td>
    </tr>
    <tr>
      <td><code>mathvariant</code></td>
      <td><a href="Web-MathML-Reference-Global_attributes--5dcc37c8c6.md">All MathML elements</a></td>
      <td>The logical class of token elements, which varies in typography.</td>
    </tr>
    <tr>
      <td><code>maxsize</code></td>
      <td>[mo](Web-MathML-Reference-Element-mo--cc8418bafa.md)</td>
      <td>A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the maximum size of the operator when it is stretchy.</td>
    </tr>
    <tr>
      <td><code>minsize</code></td>
      <td>[mo](Web-MathML-Reference-Element-mo--cc8418bafa.md)</td>
      <td>A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the minimum size of the operator when it is stretchy.</td>
    </tr>
    <tr>
      <td><code>movablelimits</code></td>
      <td>[mo](Web-MathML-Reference-Element-mo--cc8418bafa.md)</td>
      <td>
        A <a href="Web-MathML-Reference-Values--a85f3c707a.md"><code>&lt;boolean&gt;</code></a> indicating whether attached under- and overscripts move to sub- and superscript positions when <a href="https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/math-style">math-style</a> is set to <code>compact</code>.
      </td>
    </tr>
    <tr>
      <td><code>notation</code></td>
      <td>[menclose](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/menclose)</td>
      <td>
        A list of notations, separated by white space, to apply to the child
        elements.
      </td>
    </tr>
    <tr>
      <td><code>numalign</code> *[deprecated]*</td>
      <td>[mfrac](Web-MathML-Reference-Element-mfrac--baa249641d.md)</td>
      <td>The alignment of the numerator over the fraction.</td>
    </tr>
    <tr>
      <td><code>open</code> *[deprecated]*</td>
      <td>[mfenced](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mfenced)</td>
      <td>A string for the opening delimiter.</td>
    </tr>
    <tr>
      <td><code>rowalign</code></td>
      <td>
        [mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md),
        [mtd](Web-MathML-Reference-Element-mtd--842a33b725.md),
        [mtr](Web-MathML-Reference-Element-mtr--d87ab55d93.md)
      </td>
      <td>Specifies the vertical alignment of table cells.</td>
    </tr>
    <tr>
      <td><code>rowlines</code></td>
      <td>[mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md)</td>
      <td>Specifies table row borders.</td>
    </tr>
    <tr>
      <td><code>rowspacing</code></td>
      <td>[mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md)</td>
      <td>Specifies the space between table rows.</td>
    </tr>
    <tr>
      <td><code>rowspan</code></td>
      <td>[mtd](Web-MathML-Reference-Element-mtd--842a33b725.md)</td>
      <td>
        A non-negative integer value that indicates on how many rows does the
        cell extend.
      </td>
    </tr>
    <tr>
      <td><code>rspace</code></td>
      <td>[mo](Web-MathML-Reference-Element-mo--cc8418bafa.md)</td>
      <td>A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the amount of space after the operator.</td>
    </tr>
    <tr>
      <td><code>rquote</code> *[deprecated]*</td>
      <td>[ms](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/ms)</td>
      <td>
        The closing quote to enclose the content. The default value is <code>&amp;quot;</code>.
      </td>
    </tr>
    <tr>
      <td><code>scriptlevel</code></td>
      <td><a href="Web-MathML-Reference-Global_attributes--5dcc37c8c6.md">All MathML elements</a></td>
      <td>
        Specifies a <a href="../web-css/Web-CSS-Reference-Properties-math-depth--5f3f55b240.md">math-depth</a> for the element. See the <a href="Web-MathML-Reference-Global_attributes-scriptlevel--83a502a6b5.md">scriptlevel page</a> for accepted values and mapping.
      </td>
    </tr>
    <tr>
      <td><code>scriptminsize</code> *[deprecated]*</td>
      <td>[mstyle](Web-MathML-Reference-Element-mstyle--7f55a141aa.md)</td>
      <td>
        Specifies a minimum font size allowed due to changes in
        <code>scriptlevel</code>.
      </td>
    </tr>
    <tr>
      <td><code>scriptsizemultiplier</code> *[deprecated]*</td>
      <td>[mstyle](Web-MathML-Reference-Element-mstyle--7f55a141aa.md)</td>
      <td>
        Specifies the multiplier to be used to adjust font size due to changes
        in <code>scriptlevel</code>.
      </td>
    </tr>
    <tr>
      <td><code>selection</code> *[deprecated]*</td>
      <td>[maction](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/maction)</td>
      <td>The child element visible, only taken into account for some <code>actiontype</code> values.</td>
    </tr>
    <tr>
      <td><code>separator</code></td>
      <td>[mo](Web-MathML-Reference-Element-mo--cc8418bafa.md)</td>
      <td>
      A <a href="Web-MathML-Reference-Values--a85f3c707a.md"><code>&lt;boolean&gt;</code></a> specifying whether
        the operator is a separator (such as commas).
         There is no visual effect for this attribute.
      </td>
    </tr>
    <tr>
      <td><code>separators</code> *[deprecated]*</td>
      <td>[mfenced](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mfenced)</td>
      <td>
        A sequence of zero or more characters to be used for different
        separators.
      </td>
    </tr>
    <tr>
      <td><code>stretchy</code></td>
      <td>[mo](Web-MathML-Reference-Element-mo--cc8418bafa.md)</td>
      <td>
        A <a href="Web-MathML-Reference-Values--a85f3c707a.md"><code>&lt;boolean&gt;</code></a> indicating whether the operator stretches to the size of the adjacent element.
      </td>
    </tr>
    <tr>
      <td><code>subscriptshift</code> *[deprecated]*</td>
      <td>
        [msub](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/msub),
        [msubsup](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/msubsup),
        [mmultiscripts](Web-MathML-Reference-Element-mmultiscripts--a69011ae8b.md)
      </td>
      <td>
        A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the minimum amount to shift the baseline of the subscript down.
      </td>
    </tr>
    <tr>
      <td><code>superscriptshift</code> *[deprecated]*</td>
      <td>
        [msup](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/msup),
        [msubsup](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/msubsup),
        [mmultiscripts](Web-MathML-Reference-Element-mmultiscripts--a69011ae8b.md)
      </td>
      <td>
        A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the minimum amount to shift the baseline of the superscript up.
      </td>
    </tr>
    <tr>
      <td><code>symmetric</code></td>
      <td>[mo](Web-MathML-Reference-Element-mo--cc8418bafa.md)</td>
      <td>
        A <a href="Web-MathML-Reference-Values--a85f3c707a.md"><code>&lt;boolean&gt;</code></a> indicating whether a stretchy operator should be vertically symmetric around the imaginary math axis (centered fraction line).
      </td>
    </tr>
    <tr>
      <td><code>voffset</code></td>
      <td>[mpadded](Web-MathML-Reference-Element-mpadded--d1528c2c61.md)</td>
      <td>A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the vertical location of the positioning point of the child content with respect to the positioning point of the element.
</td>
    </tr>
    <tr>
      <td><code>width</code></td>
      <td>
        [mpadded](Web-MathML-Reference-Element-mpadded--d1528c2c61.md),
        [mspace](https://developer.mozilla.org/en-US/docs/Web/MathML/Reference/Element/mspace),
        [mtable](Web-MathML-Reference-Element-mtable--bbb4591683.md)
      </td>
      <td>
        A [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the desired width.
      </td>
    </tr>
    <tr>
      <td><code>xmlns</code></td>
      <td>[math](Web-MathML-Reference-Element-math--38be113c29.md)</td>
      <td>
        Specifies the URI for the MathML namespace (<code
          ><a href="https://www.w3.org/1998/Math/MathML"
            >http://www.w3.org/1998/Math/MathML</a
          ></code
        >)
      </td>
    </tr>
  </tbody>
</table>
