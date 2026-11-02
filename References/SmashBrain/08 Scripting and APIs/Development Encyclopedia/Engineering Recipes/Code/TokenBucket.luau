--!strict
-- Original research helper. Server-owned, one bucket per trusted identity.
local TokenBucket = {}
local function finite(n: number): boolean
    return n == n and n > -math.huge and n < math.huge
end
function TokenBucket.new(capacity: number, rate: number)
    assert(finite(capacity) and capacity > 0, "invalid capacity")
    assert(finite(rate) and rate >= 0, "invalid refill rate")
    local tokens = capacity
    local last: number? = nil
    return {
        take = function(now: number, cost: number): (boolean, number)
            assert(finite(now), "invalid timestamp")
            assert(finite(cost) and cost > 0, "invalid cost")
            if last ~= nil and now < last then return false, tokens end
            if last ~= nil then
                local elapsed = now - last
                -- Finite endpoints can still subtract to infinity. Do not advance
                -- the clock or mutate tokens when that arithmetic is invalid.
                if not finite(elapsed) then return false, tokens end
                local refill = elapsed * rate
                -- A positive overflowing refill saturates; no infinity * zero.
                tokens = if refill >= capacity - tokens then capacity else tokens + refill
            end
            last = now
            if cost > tokens then return false, tokens end
            tokens -= cost
            return true, tokens
        end,
    }
end
return TokenBucket
