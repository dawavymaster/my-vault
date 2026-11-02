local log = {}
local proxy = setmetatable({}, {
    __newindex = function(_, k, v)
        table.insert(log, k)
        rawset(proxy, k, v) -- actually store the value
    end
})
rawset(proxy, "x", 42) -- bypasses __newindex; no log entry
proxy.y = 7 -- triggers __newindex; log entry created
print(proxy.x, proxy.y) --> 42  7
print(#log) --> 1 (only "y" was logged)
