print(string.lower("HELLO")) -- hello
print(string.lower("Hello World!")) -- hello world!

-- Non-letter characters are unaffected
print(string.lower("Roblox 123!")) -- roblox 123!

-- Only ASCII letters are converted
print(string.lower("ABC abc")) -- abc abc
