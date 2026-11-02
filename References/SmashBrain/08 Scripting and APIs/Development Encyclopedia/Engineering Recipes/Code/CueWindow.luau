--!strict
-- Stateless forward-interval selection for authored cosmetic cue IDs.
export type Cue = {time: number, id: string}
local CueWindow = {}
function CueWindow.collect(cues: {Cue}, previous: number, current: number): {string}
    assert(previous == previous and current == current, "NaN time")
    assert(math.abs(previous) < math.huge and math.abs(current) < math.huge, "infinite time")
    if current < previous then return {} end -- seek policy belongs to caller
    local selected: {string} = {}
    for _, cue in cues do
        if cue.time > previous and cue.time <= current then table.insert(selected, cue.id) end
    end
    return selected
end
return CueWindow
