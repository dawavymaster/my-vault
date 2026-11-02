-- Extract matched substring
print(string.match("I have 42 cats", "%d+")) -- 42

-- Multiple captures
local year, month, day = string.match("2024-03-15", "(%d+)-(%d+)-(%d+)")
print(year, month, day) -- 2024 03 15

-- No match returns nil
print(string.match("hello", "%d+")) -- nil

-- Using init to skip ahead
print(string.match("foo123bar456", "%d+", 7)) -- 456

-- Anchored pattern
print(string.match("hello", "^%a+")) -- hello
