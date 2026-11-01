--!strict
--[[
	Logger (ReplicatedStorage)
	Structured JSON-line logging shared by server and client. The only allowed path to print/warn.
	Standards: System/Error-Handling-Protocols §3; System/Memory-Management (no connections, throttle table pruned).

	Usage:
	  local log = Logger.new("ProgressionService")
	  log:Info("LoadProfile", "Profile loaded", nil, { userId = player.UserId })
	  log:Error("SaveProfile", "Save failed", "DATA_201", { userId = player.UserId, attempt = 2 })

	Tests inject a sink, clock and studio flag through Logger.configure (Testing/TDD-Standards §5).
]]

local HttpService = game:GetService("HttpService")
local RunService = game:GetService("RunService")

local ErrorCodes = require(script.Parent:WaitForChild("ErrorCodes"))

type Severity = ErrorCodes.Severity
type ErrorCode = ErrorCodes.ErrorCode

-- Values must be string | number | boolean; anything else is dropped at runtime by sanitize().
export type Context = { [string]: any }

export type Entry = {
	ts: string,
	level: Severity,
	code: ErrorCode?,
	msg: string,
	module: string,
	fn: string,
	context: Context?,
	trace: string?,
}

-- Receives each entry and its encoded JSON line. Default: print (INFO/DEBUG) or warn (WARN+).
export type Sink = (entry: Entry, line: string) -> ()

export type Config = {
	sink: Sink?,
	analytics: Sink?, -- ERROR/CRITICAL hook (server sets this to its telemetry Service)
	clock: (() -> number)?, -- seconds, used for throttling
	isStudio: boolean?,
}

local THROTTLE_SECONDS = 10
local THROTTLE_PRUNE_AT = 500 -- entries before old keys are swept

local LEVEL_RANK: { [Severity]: number } = { DEBUG = 1, INFO = 2, WARN = 3, ERROR = 4, CRITICAL = 5 }
local RANK_WARN = 3
local RANK_ERROR = 4

local function defaultSink(entry: Entry, line: string)
	if LEVEL_RANK[entry.level] >= RANK_WARN then
		warn(line)
	else
		print(line)
	end
end

local settings = {
	sink = defaultSink :: Sink,
	analytics = nil :: Sink?,
	clock = os.clock :: () -> number,
	isStudio = RunService:IsStudio(),
}

-- key "<code>|<userId>" -> last emit time
local lastEmit: { [string]: number } = {}
local lastEmitCount = 0

local Logger = {}
Logger.__index = Logger

export type Logger = typeof(setmetatable({} :: { _module: string }, Logger))

function Logger.new(moduleName: string): Logger
	assert(typeof(moduleName) == "string" and moduleName ~= "", "Logger.new: moduleName required")
	return setmetatable({ _module = moduleName }, Logger)
end

-- Overrides output, analytics, clock or studio flag. Pass nil fields to keep current values.
function Logger.configure(config: Config)
	if config.sink then
		settings.sink = config.sink
	end
	if config.analytics then
		settings.analytics = config.analytics
	end
	if config.clock then
		settings.clock = config.clock
	end
	if config.isStudio ~= nil then
		settings.isStudio = config.isStudio
	end
end

-- Restores defaults and clears throttle state (tests call this in beforeEach).
function Logger.reset()
	settings.sink = defaultSink
	settings.analytics = nil
	settings.clock = os.clock
	settings.isStudio = RunService:IsStudio()
	table.clear(lastEmit)
	lastEmitCount = 0
end

local function sanitize(context: Context?): Context?
	if context == nil then
		return nil
	end
	local clean: Context = {}
	for key, value in context do
		local t = typeof(value)
		if typeof(key) == "string" and (t == "string" or t == "number" or t == "boolean") then
			clean[key] = value
		end
	end
	return clean
end

local function pruneThrottle(now: number)
	for key, t in lastEmit do
		if now - t >= THROTTLE_SECONDS then
			lastEmit[key] = nil
			lastEmitCount -= 1
		end
	end
end

-- True if this code+userId was emitted within the throttle window (§3: 1 per 10 s).
local function isThrottled(code: ErrorCode?, context: Context?): boolean
	if code == nil then
		return false
	end
	local userId = if context then context.userId else nil
	local key = `{code}|{tostring(userId)}`
	local now = settings.clock()
	local prev = lastEmit[key]
	if prev and now - prev < THROTTLE_SECONDS then
		return true
	end
	if prev == nil then
		lastEmitCount += 1
		if lastEmitCount > THROTTLE_PRUNE_AT then
			pruneThrottle(now)
		end
	end
	lastEmit[key] = now
	return false
end

function Logger._emit(self: Logger, level: Severity, fn: string, msg: string, code: ErrorCode?, context: Context?)
	if level == "DEBUG" and not settings.isStudio then
		return
	end
	if LEVEL_RANK[level] >= RANK_WARN and code == nil then
		code = "GEN_000" -- §3: code required for WARN and above
	end
	if isThrottled(code, context) then
		return
	end

	local entry: Entry = {
		ts = DateTime.now():ToIsoDate(),
		level = level,
		code = code,
		msg = msg,
		module = self._module,
		fn = fn,
		context = sanitize(context),
		trace = if LEVEL_RANK[level] >= RANK_ERROR then debug.traceback(nil, 3) else nil,
	}

	local okEncode, line = pcall(HttpService.JSONEncode, HttpService, entry)
	if not okEncode then
		line = `\{"level":"{level}","module":"{self._module}","fn":"{fn}","msg":"log encode failed"\}`
	end

	settings.sink(entry, line)
	local analytics = settings.analytics
	if analytics and LEVEL_RANK[level] >= RANK_ERROR then
		local okHook = pcall(analytics, entry, line)
		if not okHook then
			defaultSink(entry, `[Logger] analytics hook failed for {self._module}.{fn}`)
		end
	end
end

function Logger.Debug(self: Logger, fn: string, msg: string, context: Context?)
	self:_emit("DEBUG", fn, msg, nil, context)
end

function Logger.Info(self: Logger, fn: string, msg: string, code: ErrorCode?, context: Context?)
	self:_emit("INFO", fn, msg, code, context)
end

function Logger.Warn(self: Logger, fn: string, msg: string, code: ErrorCode, context: Context?)
	self:_emit("WARN", fn, msg, code, context)
end

function Logger.Error(self: Logger, fn: string, msg: string, code: ErrorCode, context: Context?)
	self:_emit("ERROR", fn, msg, code, context)
end

function Logger.Critical(self: Logger, fn: string, msg: string, code: ErrorCode, context: Context?)
	self:_emit("CRITICAL", fn, msg, code, context)
end

return Logger
