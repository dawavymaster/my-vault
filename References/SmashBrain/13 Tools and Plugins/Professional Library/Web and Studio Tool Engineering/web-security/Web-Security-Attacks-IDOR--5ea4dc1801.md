---
title: MDN — Insecure Direct Object Reference (IDOR)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/IDOR
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 260b8368d667d0af5b6ac9d5b32d0432149d0ead61ae79f855f63f5f4e32168f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 847
---

# MDN — Insecure Direct Object Reference (IDOR)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Authentication](../glossary/Glossary-Authentication--28dc5328c7.md) · [Express web framework (Node.js/JavaScript)](../learn_web_development/Learn_web_development-Extensions-Server-side-Express_Nodejs--737e98bec6.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [401 Unauthorized](../web-http/Web-HTTP-Reference-Status-401--1d4721811e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/IDOR) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/idor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/attacks/idor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**Insecure Direct Object Reference (IDOR)** is a vulnerability that allows an attacker to exploit insufficient access control and insecure exposure of object identifiers, such as database keys or file paths.

Websites often want to serve different content to different users: for example, a shopping website might let each user view their purchase history. Websites can identify users by [authenticating](../glossary/Glossary-Authentication--28dc5328c7.md) them, using a method such as a password or a passkey. Often, once a website has authenticated a user, they will set a session cookie in that user's browser: then, when the user makes a request, the server will know that the request came from this authenticated user.

However, as well as checking that the request came from an authenticated user, the server must implement access control for the resources that the user requests: that is, they must check that this user is allowed to access the specific resource requested. For example, each authenticated user must only be allowed to see their own purchase history.

If a server does not implement access control for resources, then an attacker who is signed into the site may be able to access the resources belonging to a different user. This is called an Insecure Direct Object Reference (IDOR) attack.

## Example scenarios

The classic IDOR attack happens when the server only checks that the user is authenticated, but not whether they are authorized to access an object reference. In a typical flow, the attacker:

1. Logs in as a normal user.
2. Finds a URL, form field, or a file that references a user or resource ID (e.g., 1234).
3. Modifies the ID to another value (e.g., 1233).
4. Gains unauthorized access to another user's data.

In the following sections we'll explore some concrete examples of this attack.

### URL tampering

A common type of IDOR attack involves manipulation of direct object references in the URL. The "1234" in the following URLs is an identifier for the user's record in the server's database. If an attacker changes this number to any other number (say "1235") and gains access to another user's information, your application is vulnerable to Insecure Direct Object Reference.

```http
# The attacker is logged in as user 1234
https://example.org/user/id/1234

# The attacker changes the id in the URL and gains access to a different user
https://example.org/user/id/1235
```

For example, in the [Express](../learn_web_development/Learn_web_development-Extensions-Server-side-Express_Nodejs--737e98bec6.md) code below, the value given in the URL is available as `req.params.id`, and we use that value to retrieve the corresponding record in the database. We also check that the request is from an authenticated user, by (calling the `isAuthenticated` function). But critically, we don't check that the ID of the authenticated user matches the ID in the URL, and this enables one authenticated user (the attacker) to get a page for a different authenticated user (the victim).

```js example-bad
app.get("/user/id/:id", (req, res) => {
  const user = db.users.find(req.params.id);
  if (req.isAuthenticated()) {
    // Authentication is not enough!
    res.render("user", { user });
  }
});
```

Instead, you should implement rules to authorize access to user information. For example, only render the user page if the logged-in user id matches with the requested user id. Otherwise return an HTTP [401](../web-http/Web-HTTP-Reference-Status-401--1d4721811e.md) `Unauthorized` response.

```js
app.get("/user/id/:id", (req, res) => {
  const user = db.users.find(req.params.id);
  if (req.isAuthenticated() && req.session.userId === req.params.id) {
    res.render("user", { user });
  } else {
    return res.status(401).json({ message: "Unauthorized" });
  }
});
```

### Document manipulation

Similar to URL tampering, the document body of a page can be manipulated by an attacker by modifying values of [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) elements, like radio buttons, checkboxes, or (hidden) [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements in the browser's developer tools.
For example, maybe your application doesn't provide the user's ID in the URL but instead passes the user ID in a hidden form element:

```html
<form action="updateUser" method="POST">
  <input type="hidden" name="user_id" value="1234" />
  <button type="submit">Update profile</button>
</form>
```

If no server-side access control is performed, the attacker can manipulate the `user_id` value in the hidden `<input>` element to a different user ID and might be able to modify the profile without authorization.

### File access

A special case of IDOR attacks is access to files or directories that aren't protected by access control. For example, if you provide a folder for PDF file uploads and the uploads get named sequentially, an attacker can guess the filenames and download them all if no access control is provided. Potentially, other files in unprotected directories, such as server configuration files, can be obtained as well which could lead to additional vulnerabilities.

```http
https://example.org/static/pdfs/1.pdf
https://example.org/static/pdfs/2.pdf
```

## Defenses against IDOR

### Access control for each object

The most important mitigation for IDOR attacks is to implement server-side access control checks for each object that users try to access. Always verify that the authenticated user has the right to access or perform actions on the targeted object.

### Identifier complexity

Ensure that identifiers for resources can't be guessed by an attacker. Do not expose any personally identifiable information (PII), like user names or email addresses in the URL. Instead use a unique non-guessable token to represent the user. You can use more complex IDs as primary keys, like [UUIDs](https://developer.mozilla.org/en-US/docs/Glossary/UUID), and make it harder to guess valid values. However, this only reduces the likelihood of guessing valid IDs and does not replace the need for proper access control.

## Defense summary checklist

- Always verify that the authenticated user is authorized to access or modify the object.
- Avoid exposing predictable, sequential, or sensitive object identifiers (like user IDs or email addresses).
- Use more complex IDs that are harder to predict (for example, UUIDs).

## See also

- [OWASP: Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html)
