print(string.len("Hello")) -- 5
print(string.len(""))      -- 0

-- Embedded null bytes are counted
local s = "ab\0cd"
print(string.len(s)) -- 5

-- Equivalent to the # length operator
local str = "Roblox"
print(string.len(str) == #str) -- true
