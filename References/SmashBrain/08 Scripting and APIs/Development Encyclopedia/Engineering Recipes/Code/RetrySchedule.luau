--!strict
-- Computes delay only. Caller owns yielding, classification, deadlines and cancellation.
local RetrySchedule = {}
function RetrySchedule.delay(attempt: number, base: number, cap: number, unitRandom: number): number
    assert(attempt >= 1 and attempt <= 64 and attempt % 1 == 0, "attempt must be 1..64")
    assert(base > 0 and base < math.huge and cap >= base and cap < math.huge, "invalid bounds")
    assert(unitRandom >= 0 and unitRandom <= 1, "random must be 0..1")
    local ceiling = math.min(cap, base * 2 ^ (attempt - 1))
    return ceiling * (0.5 + unitRandom * 0.5)
end
return RetrySchedule
