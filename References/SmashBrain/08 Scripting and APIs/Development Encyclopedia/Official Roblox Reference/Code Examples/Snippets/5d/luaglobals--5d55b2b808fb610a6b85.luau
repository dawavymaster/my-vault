local fallback = {x = 10}
local t = setmetatable({}, {__index = fallback})
print(t.x) --> 10 (found via __index)
print(rawget(t, "x")) --> nil (not in t itself)
t.y = 20
print(rawget(t, "y")) --> 20 (stored directly in t)
