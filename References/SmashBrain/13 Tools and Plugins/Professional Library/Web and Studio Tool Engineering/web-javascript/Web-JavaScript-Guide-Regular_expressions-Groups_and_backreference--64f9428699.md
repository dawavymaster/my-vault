---
title: MDN — Groups and backreferences
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions/Groups_and_backreferences
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cd2e1e1b5b4a8f75ead461d35ab11ee8cf72732a714910464d88b981ca624d4f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1039
---

# MDN — Groups and backreferences

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Regular expressions](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) · [Assertions](Web-JavaScript-Guide-Regular_expressions-Assertions--d83066c9e5.md) · [Character classes](Web-JavaScript-Guide-Regular_expressions-Character_classes--6c27d6afec.md) · [Quantifiers](Web-JavaScript-Guide-Regular_expressions-Quantifiers--87f6b9dbbc.md) · [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) · [String.prototype.match()](Web-JavaScript-Reference-Global_Objects-String-match--67ee1c1087.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions/Groups_and_backreferences) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/guide/regular_expressions/groups_and_backreferences/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/guide/regular_expressions/groups_and_backreferences/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Groups group multiple patterns as a whole, and capturing groups provide extra submatch information when using a regular expression pattern to match against a string. Backreferences refer to a previously captured group in the same regular expression.

[MDN InteractiveExample — JavaScript Demo: RegExp Groups and backreferences](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions/Groups_and_backreferences)

```js interactive-example
// Groups
const imageDescription = "This image has a resolution of 1440×900 pixels.";
const regexpSize = /(\d+)×(\d+)/;
const match = imageDescription.match(regexpSize);
console.log(`Width: ${match[1]} / Height: ${match[2]}.`);
// Expected output: "Width: 1440 / Height: 900."

// Backreferences
const findDuplicates = "foo foo bar";
const regex = /\b(\w+)\s+\1\b/g;
console.log(findDuplicates.match(regex));
// Expected output: Array ["foo foo"]
```

## Types

<table class="standard-table">
  <thead>
    <tr>
      <th scope="col">Characters</th>
      <th scope="col">Meaning</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>(<em>x</em>)</code></td>
      <td>
        <p>
          <a href="Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md"><strong>Capturing group:</strong></a>
          Matches <code><em>x</em></code> and
          remembers the match. For example, <code>/(foo)/</code> matches and
          remembers "foo" in "foo bar".
        </p>
        <p>
          A regular expression may have multiple capturing groups. In results,
          matches to capturing groups typically in an array whose members are in
          the same order as the left parentheses in the capturing group. This is
          usually just the order of the capturing groups themselves. This
          becomes important when capturing groups are nested. Matches are
          accessed using the index of the result's elements (<code
            >[1], …, [n]</code
          >) or from the predefined <code>RegExp</code> object's properties
          (<code>$1, …, $9</code>).
        </p>
        <p>
          Capturing groups have a performance penalty. If you don't need the
          matched substring to be recalled, prefer non-capturing parentheses
          (see below).
        </p>
        <p>
          <code
            ><a
              href="Web-JavaScript-Reference-Global_Objects-String-match--67ee1c1087.md"
              >String.prototype.match()</a
            ></code
          >
          won't return groups if the <code>/.../g</code> flag is set. However,
          you can still use
          <code
            ><a
              href="Web-JavaScript-Reference-Global_Objects-String-matchAll--739e52b9b7.md"
              >String.prototype.matchAll()</a
            ></code
          >
          to get all matches.
        </p>
      </td>
    </tr>
    <tr>
      <td><code>(?&#x3C;Name>x)</code></td>
      <td>
        <p>
          <a href="Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md"><strong>Named capturing group:</strong></a>
          Matches "x" and stores it on
          the groups property of the returned matches under the name specified
          by <code>&#x3C;Name></code>. The angle brackets (<code>&#x3C;</code>
          and <code>></code>) are required for group name.
        </p>
        <p>
          For example, to extract the United States area code from a phone
          number, we could use <code>/\((?&#x3C;area>\d\d\d)\)/</code>. The
          resulting number would appear under <code>matches.groups.area</code>.
        </p>
      </td>
    </tr>
    <tr>
      <td><code>(?:<em>x</em>)</code></td>
      <td>
        <p>
          <a href="Web-JavaScript-Reference-Regular_expressions-Non-capturing_group--3ec17f8880.md"><strong>Non-capturing group:</strong></a>
          Matches "x" but does not remember
          the match. The matched substring cannot be recalled from the resulting
          array's elements (<code>[1], …, [n]</code>) or from the predefined
          <code>RegExp</code> object's properties (<code>$1, …, $9</code>).
        </p>
      </td>
    </tr>
    <tr>
      <td><code>(?<em>flags</em>:<em>x</em>)</code>, <code>(?<em>flags</em>-<em>flags</em>:<em>x</em>)</code></td>
      <td>
        <p>
          <a href="Web-JavaScript-Reference-Regular_expressions-Modifier--56514cb426.md"><strong>Modifier:</strong></a>
          Enables or disables the specified flags only to the enclosed pattern. Only the <code>i</code>, <code>m</code>, and <code>s</code> flags can be used in a modifier.
        </p>
      </td>
    </tr>
    <tr>
      <td>
        <code>\<em>n</em></code>
      </td>
      <td>
        <p>
          <a href="Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md"><strong>Backreference:</strong></a>
          Where "n" is a positive integer. Matches the same substring matched by
          the nth capturing group in the regular expression
          (counting left parentheses). For example,
          <code>/apple(,)\sorange\1/</code> matches "apple, orange," in "apple,
          orange, cherry, peach".
        </p>
      </td>
    </tr>
    <tr>
      <td><code>\k&#x3C;Name></code></td>
      <td>
        <p>
          <a href="Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md"><strong>Named backreference:</strong></a>
          A back reference to the last substring matching the
          <strong>Named capture group</strong> specified by
          <code>&#x3C;Name></code>.
        </p>
        <p>
          For example,
          <code>/(?&#x3C;title>\w+), yes \k&#x3C;title>/</code> matches "Sir,
          yes Sir" in "Do you copy? Sir, yes Sir!".
        </p>
        <div class="notecard note">
          <p>
            <strong>Note:</strong> <code>\k</code> is used literally here to
            indicate the beginning of a back reference to a Named capture group.
          </p>
        </div>
      </td>
    </tr>
  </tbody>
</table>

## Examples

### Using groups

In this example, we match two words in a structured format by using capturing groups to remember them. `\w+` matches one or more word characters, and the parentheses `()` create a capturing group. The `g` flag is used to match all occurrences.

```js
const personList = `First_Name: John, Last_Name: Doe
First_Name: Jane, Last_Name: Smith`;

const regexpNames = /First_Name: (\w+), Last_Name: (\w+)/g;
for (const match of personList.matchAll(regexpNames)) {
  console.log(`Hello ${match[1]} ${match[2]}`);
}
```

See more examples in the [capturing group](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md) reference.

### Using named groups

This example is the same as above, but we use named capturing groups to remember the matched words instead. This way, we can access the matched words by their meanings.

```js
const personList = `First_Name: John, Last_Name: Doe
First_Name: Jane, Last_Name: Smith`;

const regexpNames =
  /First_Name: (?<firstName>\w+), Last_Name: (?<lastName>\w+)/g;
for (const match of personList.matchAll(regexpNames)) {
  console.log(`Hello ${match.groups.firstName} ${match.groups.lastName}`);
}
```

See more examples in the [named capturing group](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md) reference.

### Using groups and back references

In this example, we first match a single or double quote character with `['"]`, remember it, match an arbitrary number of characters with `.*?` (`*?` is a [non-greedy quantifier](Web-JavaScript-Guide-Regular_expressions-Quantifiers--87f6b9dbbc.md)), until we match the remembered quote character again with `\1`. The `\1` is a backreference to the first capturing group, which matches the same type of quote. The result will therefore be two strings: `"'"` and `'"'`.

```js
const quote = `Single quote "'" and double quote '"'`;
const regexpQuotes = /(['"]).*?\1/g;
for (const match of quote.matchAll(regexpQuotes)) {
  console.log(match[0]);
}
```

See more examples in the [backreference](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md) reference.

### Using groups and match indices

By providing the `d` flag, the indices of each capturing group is returned. This is especially useful if you are correlating each matched group with the original text — for example, to provide compiler diagnostics.

```js
const code = `function add(x, y) {
  return x + y;
}`;
const functionRegexp =
  /(function\s+)(?<name>[$_\p{ID_Start}][$\p{ID_Continue}]*)/du;
const match = functionRegexp.exec(code);
const lines = code.split("\n");
lines.splice(
  1,
  0,
  " ".repeat(match.indices[1][1] - match.indices[1][0]) +
    "^".repeat(match.indices.groups.name[1] - match.indices.groups.name[0]),
);
console.log(lines.join("\n"));
// function add(x, y) {
//          ^^^
//   return x + y;
// }
```

## See also

- [Regular expressions](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) guide
- [Character classes](Web-JavaScript-Guide-Regular_expressions-Character_classes--6c27d6afec.md) guide
- [Assertions](Web-JavaScript-Guide-Regular_expressions-Assertions--d83066c9e5.md) guide
- [Quantifiers](Web-JavaScript-Guide-Regular_expressions-Quantifiers--87f6b9dbbc.md) guide
- [`RegExp`](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md)
- [Regular expressions](Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) reference
- [Backreference: `\1`, `\2`](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md)
- [Capturing group: `(...)`](Web-JavaScript-Reference-Regular_expressions-Capturing_group--6630578e0a.md)
- [Named backreference: `\k<name>`](Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md)
- [Named capturing group: `(?<name>...)`](Web-JavaScript-Reference-Regular_expressions-Named_capturing_grou--d2e2268e7a.md)
- [Non-capturing group: `(?:...)`](Web-JavaScript-Reference-Regular_expressions-Non-capturing_group--3ec17f8880.md)
