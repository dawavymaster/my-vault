> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau debug Library

> [!warning] Option `a` is described two ways
> Checked 2026-10-22. [debug](https://create.roblox.com/docs/reference/engine/libraries/debug). The library is sandboxed. `debug.getinfo` is not available. The returns line says `debug.info` returns one value per character in `options`. The same page says option `a` is a number and a boolean: the parameter count, and whether the function is variadic.

`debug.traceback` returns a string and does not stop the script. `message` is the first line. `level` defaults to `1`. Level `1` is the call of `traceback` itself. Level `2` is its caller. A second form takes a `thread` from `coroutine.create`, then the message and the level. The page says the result is often inaccurate against the source, and the format may change. Do not parse it for script names or line numbers.

`debug.info` guarantees its format. `options` may contain each of `s`, `l`, `n`, `a`, and `f` at most once. Values come back in that character order.

- `s` is the source identifier, the full name of the script.
- `l` is a number. With a level, it is the line of that call. With a function, it is the line where that function is defined.
- `n` is the function name. It may be `nil` for an anonymous function, or for a C function with no debug name.
- `a` is the arity. See the callout.
- `f` is the function that was inspected.

Level `1` is the function calling `debug.info`. Level `2` is its caller. The other forms are `debug.info(function, options)` and `debug.info(thread, level, options)`. The page does not publish a maximum level.

The same page also has `profilebegin` and `profileend` for the MicroProfiler, `getmemorycategory`, `setmemorycategory`, and `resetmemorycategory` for the current thread's memory tag, and `dumpcodesize`, which works only from the Studio command bar. See [[Script Computation Cost]] and [[Luau Native Code Generation]].

## Links
[[Luau Language]] · [[Coroutines]] · [[Luau Error Handling]] · [[Script Computation Cost]] · [[Luau Native Code Generation]]
