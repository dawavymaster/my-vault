print(string.upper("hello")) -- HELLO
print(string.upper("Hello World!")) -- HELLO WORLD!

-- Non-letter characters are unaffected
print(string.upper("roblox 123!")) -- ROBLOX 123!

-- Only ASCII letters are converted
print(string.upper("abc ABC")) -- ABC ABC
