local t = setmetatable({1, 2, 3}, {__len = function() return 999 end})
print(#t) --> 999 (metamethod fires)
print(rawlen(t)) --> 3 (actual array length)
print(rawlen("hello")) --> 5
