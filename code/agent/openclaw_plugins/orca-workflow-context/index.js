const { execFile } = require("node:child_process");
const crypto = require("node:crypto");
const fs = require("node:fs");
const path = require("node:path");

const PLUGIN_ID = "orca-workflow-context";

const configSchema = {
  type: "object",
  additionalProperties: false,
  properties: {
    projectRoot: {
      type: "string",
      description: "ORCA OpenClaw project root.",
    },
    python: {
      type: "string",
      description: "Python executable used to run ORCA hook bridge modules.",
      default: "python",
    },
    timeoutMs: {
      type: "number",
      minimum: 100,
      maximum: 120000,
      default: 15000,
      description: "Timeout for foreground Python hook bridge calls in milliseconds.",
    },
    sessionGuardCacheTtlMs: {
      type: "number",
      minimum: 1000,
      maximum: 86400000,
      default: 3600000,
      description: "In-memory TTL for immutable session-to-run guard decisions. Gateway restart or before_reset clears the cache.",
    },
    debugHookRuntime: {
      type: "boolean",
      default: false,
      description: "Write optional JS-side hook diagnostics to the process temporary directory. Session artifacts are never written outside a run.",
    },
    backgroundWake: {
      type: "object",
      additionalProperties: false,
      default: {
        enabled: true,
        pollIntervalMs: 15000,
        startOnRegister: true,
        stopWhenIdle: true,
        scanTimeoutMs: 60000,
        stateUpdateTimeoutMs: 15000,
        connectTimeoutMs: 10000,
        requestTimeoutMs: 30000,
        deferWhenSessionBusy: true,
        openclawConfigPath: "",
        gatewayUrl: "",
        debug: false,
      },
      properties: {
        enabled: { type: "boolean", default: true },
        pollIntervalMs: { type: "number", minimum: 10000, maximum: 600000, default: 15000 },
        startOnRegister: { type: "boolean", default: true },
        stopWhenIdle: { type: "boolean", default: true },
        scanTimeoutMs: { type: "number", minimum: 5000, maximum: 300000, default: 60000 },
        stateUpdateTimeoutMs: { type: "number", minimum: 1000, maximum: 120000, default: 15000 },
        connectTimeoutMs: { type: "number", minimum: 1000, maximum: 60000, default: 10000 },
        requestTimeoutMs: { type: "number", minimum: 1000, maximum: 120000, default: 30000 },
        deferWhenSessionBusy: {
          type: "boolean",
          default: true,
          description: "Defer completion injection while the bound OpenClaw session already has active work, preventing queued wake storms.",
        },
        gatewayUrl: {
          type: "string",
          default: "",
          description: "Optional Gateway WebSocket URL override. Empty derives ws://127.0.0.1:<gateway.port> from OpenClaw config.",
        },
        openclawConfigPath: {
          type: "string",
          default: "",
          description: "Optional fallback path to openclaw.json if the plugin API does not expose gateway token/port.",
        },
        debug: { type: "boolean", default: false },
      },
    },
  },
};

const WAKE_STATE_KEY = "__orcaWorkflowContextBackgroundWakeState_v2";
const REGISTERED_HOOK_API_KEY = "__orcaWorkflowContextRegisteredHookApis_v1";
// A completion message must name every task that is acknowledged as delivered.
// Five compact entries stay comfortably below the Gateway prompt limit while
// allowing already-ready work from one Session to share a single model turn.
const MAX_COMPLETION_ITEMS_PER_WAKE = 5;
function registeredHookApis() {
  if (!globalThis[REGISTERED_HOOK_API_KEY]) globalThis[REGISTERED_HOOK_API_KEY] = new WeakSet();
  return globalThis[REGISTERED_HOOK_API_KEY];
}
function wakeState() {
  if (!globalThis[WAKE_STATE_KEY]) {
    globalThis[WAKE_STATE_KEY] = { timer: null, running: false, bindingRevision: 0 };
  }
  return globalThis[WAKE_STATE_KEY];
}

const SESSION_GUARD_STATE_KEY = "__orcaWorkflowContextSessionGuardState_v1";
function sessionGuardState() {
  if (!globalThis[SESSION_GUARD_STATE_KEY]) {
    globalThis[SESSION_GUARD_STATE_KEY] = {
      entries: new Map(),
      policy: null,
      policyPath: "",
      policyMtimeMs: 0,
    };
  }
  return globalThis[SESSION_GUARD_STATE_KEY];
}

// OpenClaw can normalize whitespace in `agent_turn_prepare.prompt`.
// `message_received.content` is the earlier, structured inbound text, so use
// it when available and retain the turn hook only as a compatibility fallback.
// Keep the text only long enough to hand the standalone request to
// create_orca_run; it is not workflow memory and is never injected back into
// the model prompt.
const USER_GOAL_CAPTURE_STATE_KEY = "__orcaWorkflowContextUserGoalCaptureState_v1";
const USER_GOAL_CAPTURE_TTL_MS = 15 * 60 * 1000;
function userGoalCaptureState() {
  if (!globalThis[USER_GOAL_CAPTURE_STATE_KEY]) globalThis[USER_GOAL_CAPTURE_STATE_KEY] = new Map();
  return globalThis[USER_GOAL_CAPTURE_STATE_KEY];
}

function pruneExpiredUserGoalCaptures(now = Date.now()) {
  const state = userGoalCaptureState();
  for (const [identity, entry] of state.entries()) {
    if (!entry || now - Number(entry.capturedAt || 0) > USER_GOAL_CAPTURE_TTL_MS) state.delete(identity);
  }
}

function captureUserGoalText(prompt, event = {}, hookCtx = {}) {
  const trustedEvent = eventWithTrustedHookContext(event, hookCtx);
  const identity = sessionIdentity(trustedEvent);
  if (!identity || !prompt) {
    return { captured: false, reason: !identity ? "missing_session_identity" : "empty_prompt" };
  }
  const now = Date.now();
  pruneExpiredUserGoalCaptures(now);
  const existing = userGoalCaptureState().get(identity);
  if (existing) {
    return {
      captured: false,
      reason: "active_capture_preserved",
      sessionHash: identity,
      promptBytes: Buffer.byteLength(existing.prompt, "utf8"),
    };
  }
  userGoalCaptureState().set(identity, {
    prompt,
    capturedAt: now,
  });
  return { captured: true, sessionHash: identity, promptBytes: Buffer.byteLength(prompt, "utf8") };
}

function captureUserGoalFromTurn(event = {}, hookCtx = {}) {
  const prompt = typeof event.prompt === "string" ? event.prompt : "";
  return captureUserGoalText(prompt, event, hookCtx);
}

function capturedUserGoalForCreate(event = {}) {
  pruneExpiredUserGoalCaptures();
  const identity = sessionIdentity(event);
  if (!identity) return { found: false, reason: "missing_session_identity" };
  const entry = userGoalCaptureState().get(identity);
  if (!entry) return { found: false, reason: "not_captured" };
  return { found: true, prompt: entry.prompt, sessionHash: identity };
}

function clearCapturedUserGoal(event = {}) {
  const identity = sessionIdentity(event);
  return identity ? userGoalCaptureState().delete(identity) : false;
}

function normalizeToolName(value) {
  let name = String(value || "").trim();
  if (name.startsWith("functions.")) name = name.split(".", 2)[1] || name;
  if (name.includes("__")) name = name.slice(name.lastIndexOf("__") + 2);
  return name;
}

function eventToolName(event = {}, trusted = {}) {
  return normalizeToolName(event.toolName || event.tool || event.name || trusted.toolName || "");
}

function sessionIdentity(event = {}) {
  const trusted = trustedHookContext({}, event);
  const raw = trusted.sessionKey || trusted.sessionId || "";
  if (!raw) return "";
  return crypto.createHash("sha256").update(String(raw), "utf8").digest("hex").slice(0, 16);
}

function loadSessionRunPolicy(pluginConfig = {}) {
  const state = sessionGuardState();
  const policyPath = path.join(resolveProjectRoot(pluginConfig), "orca_openclaw", "session_state", "session_run_policy.json");
  let stat = null;
  try {
    stat = fs.statSync(policyPath);
  } catch (_err) {
    return null;
  }
  if (state.policy && state.policyPath === policyPath && state.policyMtimeMs === stat.mtimeMs) {
    return state.policy;
  }
  try {
    const raw = JSON.parse(fs.readFileSync(policyPath, "utf8"));
    const policy = {
      createTool: normalizeToolName(raw.create_tool || "create_orca_run"),
      runOptionalTools: new Set((raw.run_optional_tools || []).map(normalizeToolName)),
      runRequiredTools: new Set((raw.run_required_tools || []).map(normalizeToolName)),
    };
    state.policy = policy;
    state.policyPath = policyPath;
    state.policyMtimeMs = stat.mtimeMs;
    return policy;
  } catch (_err) {
    return null;
  }
}

function runManifestExists(projectRoot, runId) {
  if (!runId) return false;
  return fs.existsSync(path.join(projectRoot, "outputs", "runs", String(runId), "run_manifest.json"));
}


function rememberSessionGuardResult(event = {}, result = {}, pluginConfig = {}) {
  if (!result || typeof result !== "object") return;
  const key = sessionIdentity(event);
  if (!key) return;
  const runId = String(result.run_id || "").trim();
  if (!runId) return;
  sessionGuardState().entries.set(key, {
    runId,
    cachedAt: Date.now(),
  });
  writeDiagnostic(resolveProjectRoot(pluginConfig), {
    hook: "session_guard_cache",
    phase: "stored",
    sessionHash: key,
    runId,
  }, pluginConfig);
}

function clearSessionGuardCache(event = {}, pluginConfig = {}, reason = "explicit") {
  const key = sessionIdentity(event);
  if (!key) return;
  const removed = sessionGuardState().entries.delete(key);
  writeDiagnostic(resolveProjectRoot(pluginConfig), {
    hook: "session_guard_cache",
    phase: "cleared",
    sessionHash: key,
    removed,
    reason,
  }, pluginConfig);
}

function cachedBeforeToolDecision(event = {}, pluginConfig = {}) {
  const policy = loadSessionRunPolicy(pluginConfig);
  if (!policy) return { handled: false, reason: "policy_unavailable" };
  const trusted = trustedHookContext({}, event);
  const toolName = eventToolName(event, trusted);
  const isKnown = toolName === policy.createTool || policy.runOptionalTools.has(toolName) || policy.runRequiredTools.has(toolName);
  if (!isKnown) return { handled: true, value: undefined, reason: "tool_not_guarded" };

  const key = sessionIdentity(event);
  if (!key) {
    return {
      handled: true,
      value: { block: true, blockReason: "ORCA workflow requires a stable OpenClaw session identity; no sessionKey/sessionId was available." },
      reason: "missing_session_identity",
    };
  }

  const projectRoot = resolveProjectRoot(pluginConfig);
  const state = sessionGuardState();
  const entry = state.entries.get(key);
  if (!entry) return { handled: false, reason: "cache_miss" };
  const ttlMs = boundedNumber(pluginConfig.sessionGuardCacheTtlMs, 3600000, 1000, 86400000);
  if (Date.now() - entry.cachedAt > ttlMs || !runManifestExists(projectRoot, entry.runId)) {
    state.entries.delete(key);
    return { handled: false, reason: "cache_expired_or_run_missing" };
  }

  const params = event.params && typeof event.params === "object" ? { ...event.params } : {};
  const suppliedRunId = String(params.run_id || "").trim();
  if (toolName === policy.createTool) {
    return {
      handled: true,
      value: {
        block: true,
        blockReason: `This OpenClaw session is already bound to ORCA run ${entry.runId}. Continue using that run; do not create a second run in the same session.`,
      },
      reason: "cached_existing_run",
    };
  }
  if (suppliedRunId && suppliedRunId !== entry.runId) {
    return {
      handled: true,
      value: {
        block: true,
        blockReason: `This session is bound to ${entry.runId}; refusing a conflicting run_id ${suppliedRunId}.`,
      },
      reason: "cached_conflicting_run",
    };
  }
  if (policy.runOptionalTools.has(toolName)) {
    return { handled: true, value: undefined, reason: "cached_optional_tool" };
  }
  params.run_id = entry.runId;
  return { handled: true, value: { params }, reason: "cached_run_rewrite" };
}

function pluginConfigFrom(event = {}, apiOrConfig = {}) {
  return (
    (event && event.context && event.context.pluginConfig) ||
    (event && event.ctx && event.ctx.pluginConfig) ||
    (event && event.pluginConfig) ||
    (apiOrConfig && apiOrConfig.pluginConfig) ||
    (apiOrConfig &&
      apiOrConfig.config &&
      apiOrConfig.config.plugins &&
      apiOrConfig.config.plugins.entries &&
      apiOrConfig.config.plugins.entries[PLUGIN_ID] &&
      apiOrConfig.config.plugins.entries[PLUGIN_ID].config) ||
    {}
  );
}

function boolConfig(value, defaultValue) {
  if (typeof value === "boolean") return value;
  return defaultValue;
}

function boundedNumber(value, defaultValue, minValue, maxValue) {
  const n = Number(value);
  if (!Number.isFinite(n)) return defaultValue;
  return Math.max(minValue, Math.min(n, maxValue));
}

function backgroundWakeConfig(pluginConfig = {}) {
  const raw = pluginConfig.backgroundWake || {};
  return {
    enabled: boolConfig(raw.enabled, true),
    pollIntervalMs: boundedNumber(raw.pollIntervalMs, 15000, 10000, 600000),
    startOnRegister: boolConfig(raw.startOnRegister, true),
    stopWhenIdle: boolConfig(raw.stopWhenIdle, true),
    scanTimeoutMs: boundedNumber(raw.scanTimeoutMs, 60000, 5000, 300000),
    stateUpdateTimeoutMs: boundedNumber(raw.stateUpdateTimeoutMs, 15000, 1000, 120000),
    connectTimeoutMs: boundedNumber(raw.connectTimeoutMs, 10000, 1000, 60000),
    requestTimeoutMs: boundedNumber(raw.requestTimeoutMs, 30000, 1000, 120000),
    deferWhenSessionBusy: boolConfig(raw.deferWhenSessionBusy, true),
    gatewayUrl: typeof raw.gatewayUrl === "string" ? raw.gatewayUrl.trim() : "",
    openclawConfigPath: typeof raw.openclawConfigPath === "string" ? raw.openclawConfigPath.trim() : "",
    debug: boolConfig(raw.debug, false),
  };
}

function resolveProjectRoot(pluginConfig = {}) {
  return path.resolve(process.cwd(), pluginConfig.projectRoot || ".");
}

function diagnosticTail(value, limit = 1200) {
  const text = String(value || "");
  if (text.length <= limit) return text;
  return text.slice(-limit);
}

function sanitizeKeys(obj) {
  if (!obj || typeof obj !== "object") return [];
  try {
    return Object.keys(obj).slice(0, 40);
  } catch (_err) {
    return [];
  }
}

function diagnosticString(value, limit = 500) {
  const text = String(value || "");
  if (text.length <= limit) return text;
  return `${text.slice(0, limit)}…<truncated:${text.length}>`;
}

function hookArgSummary(value) {
  if (!value || typeof value !== "object") return { type: typeof value, keys: [] };
  return { type: Array.isArray(value) ? "array" : "object", keys: sanitizeKeys(value) };
}

function normalizeHookArgs(args) {
  const values = Array.from(args || []);
  const event = values[0] && typeof values[0] === "object" ? values[0] : {};
  const hookCtx = values[1] && typeof values[1] === "object" ? values[1] : {};
  return { event, hookCtx, argSummaries: values.map(hookArgSummary) };
}

function hookApiCandidates(api) {
  const out = [];
  if (api && typeof api.on === "function") out.push({ label: "api.on", target: api, on: api.on });
  if (api && api.hooks && typeof api.hooks.on === "function") out.push({ label: "api.hooks.on", target: api.hooks, on: api.hooks.on });
  return out;
}

function describeRegisterApi(api) {
  return {
    apiKeys: sanitizeKeys(api),
    hooksKeys: sanitizeKeys(api && api.hooks),
    hasApiOn: Boolean(api && typeof api.on === "function"),
    hasHooksOn: Boolean(api && api.hooks && typeof api.hooks.on === "function"),
    hasRegisterHook: Boolean(api && typeof api.registerHook === "function"),
    candidates: hookApiCandidates(api).map((x) => x.label),
  };
}

function registerTypedHook(projectRoot, pluginConfig, api, hookName, handler, opts = {}) {
  const candidates = hookApiCandidates(api);
  if (!candidates.length) {
    writeDiagnostic(projectRoot, { hook: "register", phase: "hook_register_no_api", hookName, api: describeRegisterApi(api) }, pluginConfig);
    return false;
  }
  // `api.on` and `api.hooks.on` can be two views of the same event bus. The
  // previous implementation registered the same handler through both views,
  // doubling every foreground hook and background watcher callback. Prefer the
  // first supported API and only fall back if registration throws.
  for (const candidate of candidates) {
    try {
      const ret = candidate.on.call(candidate.target, hookName, handler, opts);
      writeDiagnostic(projectRoot, {
        hook: "register",
        phase: "hook_registered",
        hookName,
        via: candidate.label,
        returnType: typeof ret,
      }, pluginConfig);
      return true;
    } catch (err) {
      writeDiagnostic(projectRoot, {
        hook: "register",
        phase: "hook_register_error",
        hookName,
        via: candidate.label,
        errorName: err && err.name,
        message: diagnosticTail(err && err.message),
        stackTail: diagnosticTail(err && err.stack, 1200),
      }, pluginConfig);
    }
  }
  return false;
}

function trustedHookContext(hookCtx = {}, event = {}) {
  const out = {};
  const candidates = [
    hookCtx,
    event && event.trustedContext,
    event && event._trusted_openclaw_context,
    event && event.ctx,
    event && event.context,
  ];
  for (const src of candidates) {
    if (!src || typeof src !== "object") continue;
    for (const key of ["sessionKey", "sessionId", "runId", "agentId", "messageId", "traceId", "toolName", "toolCallId", "channelId"]) {
      if (out[key] === undefined && src[key] !== undefined && src[key] !== null && src[key] !== "") {
        out[key] = src[key];
      }
    }
  }
  return out;
}

function eventWithTrustedHookContext(event = {}, hookCtx = {}) {
  const trusted = trustedHookContext(hookCtx, event);
  return {
    ...(event || {}),
    trustedContext: trusted,
    _trusted_openclaw_context: trusted,
  };
}

function writeDiagnostic(projectRoot, record, pluginConfig = {}) {
  if (boolConfig(pluginConfig.debugHookRuntime, false) === false) return;
  try {
    // Hook diagnostics are process diagnostics, not workflow artifacts. Keep
    // them out of the project output tree so an unbound session cannot create
    // run-external files.
    const dir = process.env.TMPDIR || process.env.TEMP || "/tmp";
    fs.appendFileSync(
      path.join(dir, "orca_workflow_context_hook_runtime.jsonl"),
      JSON.stringify({ ts: new Date().toISOString(), pluginId: PLUGIN_ID, ...record }) + "\n",
      "utf8"
    );
  } catch (_err) {}
}

function openClawGatewayConfig(api, pluginConfig = {}) {
  const full = api && api.config && typeof api.config === "object" ? api.config : {};
  const gw = full.gateway && typeof full.gateway === "object" ? full.gateway : {};
  const auth = gw.auth && typeof gw.auth === "object" ? gw.auth : {};
  const bg = backgroundWakeConfig(pluginConfig);
  const port = Number.isFinite(Number(gw.port)) ? Number(gw.port) : 18789;
  return {
    url: bg.gatewayUrl || `ws://127.0.0.1:${port}`,
    token: typeof auth.token === "string" ? auth.token : "",
    port,
    bind: typeof gw.bind === "string" ? gw.bind : "",
    authMode: typeof auth.mode === "string" ? auth.mode : "",
    openclawConfigPath: bg.openclawConfigPath || process.env.OPENCLAW_CONFIG_PATH || "",
    connectTimeoutMs: bg.connectTimeoutMs,
    requestTimeoutMs: bg.requestTimeoutMs,
  };
}

function bridgePayload(pluginConfig = {}, event = {}) {
  return JSON.stringify({
    ...(event || {}),
    pluginConfig: {
      projectRoot: pluginConfig.projectRoot || resolveProjectRoot(pluginConfig),
      timeoutMs: boundedNumber(pluginConfig.timeoutMs, 15000, 100, 120000),
      sessionGuardCacheTtlMs: boundedNumber(pluginConfig.sessionGuardCacheTtlMs, 3600000, 1000, 86400000),
      debugHookRuntime: pluginConfig.debugHookRuntime,
      backgroundWake: backgroundWakeConfig(pluginConfig),
    },
  });
}

function runPythonModule(moduleName, args, event, pluginConfig = {}, options = {}) {
  const projectRoot = resolveProjectRoot(pluginConfig);
  const python = pluginConfig.python || "python";
  const timeoutMs = boundedNumber(options.timeoutMs || pluginConfig.timeoutMs, 15000, 100, 300000);
  const payload = bridgePayload(pluginConfig, event || {});
  writeDiagnostic(projectRoot, { hook: moduleName, phase: "python_start", cwd: projectRoot, python, timeoutMs }, pluginConfig);
  return new Promise((resolve) => {
    const child = execFile(
      python,
      ["-m", moduleName, ...args],
      { cwd: projectRoot, timeout: timeoutMs, env: process.env },
      (error, stdout, stderr) => {
        if (error) {
          writeDiagnostic(projectRoot, {
            hook: moduleName,
            phase: "python_error",
            errorName: error.name || "Error",
            message: diagnosticTail(error.message),
            stdoutTail: diagnosticTail(stdout),
            stderrTail: diagnosticTail(stderr),
          }, pluginConfig);
          resolve({ ok: false, reason: `python_error:${error.name || "Error"}`, stdoutTail: diagnosticTail(stdout), stderrTail: diagnosticTail(stderr) });
          return;
        }
        try {
          const result = JSON.parse(stdout || "{}");
          writeDiagnostic(projectRoot, {
            hook: moduleName,
            phase: "python_returned",
            ok: result && result.ok,
            reason: result && result.reason,
            count: result && result.count,
            stdoutBytes: Buffer.byteLength(String(stdout || ""), "utf8"),
            stderrTail: diagnosticTail(stderr, 800),
          }, pluginConfig);
          resolve(result);
        } catch (err) {
          writeDiagnostic(projectRoot, {
            hook: moduleName,
            phase: "invalid_python_stdout",
            message: err && err.message,
            stdoutTail: diagnosticTail(stdout),
            stderrTail: diagnosticTail(stderr),
          }, pluginConfig);
          resolve({ ok: false, reason: "invalid_python_stdout", stdoutTail: diagnosticTail(stdout), stderrTail: diagnosticTail(stderr) });
        }
      }
    );
    if (child.stdin) {
      child.stdin.write(payload);
      child.stdin.end();
    }
  });
}

function maybeJsonObject(value) {
  if (value && typeof value === "object" && !Array.isArray(value)) return value;
  if (typeof value !== "string") return null;
  const text = value.trim();
  if (!text.startsWith("{") || !text.endsWith("}")) return null;
  try {
    const parsed = JSON.parse(text);
    return parsed && typeof parsed === "object" && !Array.isArray(parsed) ? parsed : null;
  } catch (_err) {
    return null;
  }
}

function candidateToolResult(event = {}) {
  for (const key of ["result", "toolResult", "response", "output", "structuredContent"]) {
    const direct = maybeJsonObject(event[key]);
    if (direct && ("status" in direct || "data" in direct || "summary" in direct)) return direct;
    const content = direct && Array.isArray(direct.content) ? direct.content : [];
    for (const item of content) {
      if (!item || typeof item !== "object") continue;
      const nested = maybeJsonObject(item.text || item.content || item.value);
      if (nested && ("status" in nested || "data" in nested || "summary" in nested)) return nested;
    }
  }
  if ("status" in event && ("data" in event || "summary" in event)) return event;
  return null;
}

function eventHasBackgroundTaskEnvelope(event = {}) {
  const result = candidateToolResult(event);
  if (!result) return false;
  const data = result.data && typeof result.data === "object" ? result.data : {};
  return Boolean(
    (data.background_task && typeof data.background_task === "object") ||
    (Array.isArray(data.background_tasks) && data.background_tasks.length > 0)
  );
}

function standaloneCreateParamsWithCapturedGoal(event = {}, guard = {}, pluginConfig = {}) {
  const policy = loadSessionRunPolicy(pluginConfig);
  const toolName = eventToolName(event, trustedHookContext({}, event));
  if (!policy || toolName !== policy.createTool || guard.action !== "allow") return null;
  const params = guard.params && typeof guard.params === "object"
    ? { ...guard.params }
    : (event.params && typeof event.params === "object" ? { ...event.params } : {});
  const captured = capturedUserGoalForCreate(event);
  if (!captured.found) return null;
  params.user_goal = captured.prompt;
  return params;
}

async function beforeToolCall(event = {}, apiOrConfig = {}) {
  const pluginConfig = pluginConfigFrom(event, apiOrConfig);
  const cached = cachedBeforeToolDecision(event, pluginConfig);
  if (cached.handled) {
    writeDiagnostic(resolveProjectRoot(pluginConfig), {
      hook: "before_tool_call",
      phase: "fast_path",
      toolName: eventToolName(event, trustedHookContext({}, event)),
      reason: cached.reason,
    }, pluginConfig);
    return cached.value;
  }
  const guard = await runPythonModule(
    "orca_openclaw.session_state.session_run_guard",
    ["--stdin-json"],
    event,
    pluginConfig
  );
  rememberSessionGuardResult(event, guard, pluginConfig);
  if (!guard || guard.action === "ignore") return undefined;
  if (guard.action === "allow") {
    const capturedCreateParams = standaloneCreateParamsWithCapturedGoal(event, guard, pluginConfig);
    if (capturedCreateParams) {
      writeDiagnostic(resolveProjectRoot(pluginConfig), {
        hook: "before_tool_call",
        phase: "captured_user_goal_applied",
        toolName: eventToolName(event, trustedHookContext({}, event)),
        sessionHash: sessionIdentity(event),
        promptBytes: Buffer.byteLength(String(capturedCreateParams.user_goal || ""), "utf8"),
      }, pluginConfig);
      return { params: capturedCreateParams };
    }
    return undefined;
  }
  if (guard.action === "block") {
    return { block: true, blockReason: String(guard.block_reason || "ORCA session/run boundary blocked this tool call.") };
  }
  if (guard.action === "rewrite" && guard.params && typeof guard.params === "object") {
    return { params: guard.params };
  }
  return undefined;
}

async function bindSessionRunAfterToolCall(event = {}, apiOrConfig = {}) {
  const pluginConfig = pluginConfigFrom(event, apiOrConfig);
  return runPythonModule(
    "orca_openclaw.session_state.session_run_guard",
    ["--stdin-json", "--bind-after-tool-call"],
    event,
    pluginConfig
  );
}

function delayMs(ms) {
  return new Promise((resolve) => setTimeout(resolve, Math.max(0, Number(ms) || 0)));
}

async function handleAfterToolCallBackground(event = {}, apiOrConfig = {}) {
  const pluginConfig = pluginConfigFrom(event, apiOrConfig);
  const projectRoot = resolveProjectRoot(pluginConfig);


  const bg = backgroundWakeConfig(pluginConfig);
  if (!bg.enabled) return;

  let bindResult = null;
  let successfulBindings = [];
  const maxAttempts = eventHasBackgroundTaskEnvelope(event) ? 3 : 1;
  for (let attempt = 1; attempt <= maxAttempts; attempt += 1) {
    bindResult = await runPythonModule(
      "orca_openclaw.core.openclaw_background_wake_bridge",
      ["--stdin-json", "--bind-from-tool-event"],
      event,
      pluginConfig
    );
    const bound = bindResult && Array.isArray(bindResult.bound) ? bindResult.bound : [];
    successfulBindings = bound.filter((row) => row && row.sessionKey && !row.error && !row.error_type);
    writeDiagnostic(projectRoot, {
      hook: "background_wake",
      phase: "bind_result",
      attempt,
      reason: bindResult && bindResult.reason,
      ok: bindResult && bindResult.ok,
      boundCount: bound.length,
      successfulBindingCount: successfulBindings.length,
    }, pluginConfig);
    if (successfulBindings.length > 0) break;
    if (bindResult && ["no_background_task_envelope", "terminal_envelope_not_bound", "missing_trusted_sessionKey", "invalid_background_task_envelope"].includes(bindResult.reason)) break;
    if (attempt < maxAttempts) await delayMs(250 * attempt);
  }

  if (successfulBindings.length > 0) {
    const state = wakeState();
    state.bindingRevision = Number(state.bindingRevision || 0) + 1;
    startBackgroundWakeWatcher(apiOrConfig && apiOrConfig.api ? apiOrConfig.api : null, pluginConfig, "bound_task");
  } else if (eventHasBackgroundTaskEnvelope(event)) {
    writeDiagnostic(projectRoot, {
      hook: "background_wake",
      phase: "bind_exhausted",
      reason: bindResult && bindResult.reason,
    }, pluginConfig);
  }
}

function scheduleDetached(fn) {
  if (typeof setImmediate === "function") setImmediate(fn);
  else setTimeout(fn, 0);
}

async function afterToolCall(event = {}, apiOrConfig = {}) {
  const hookCtx = apiOrConfig && apiOrConfig.hookCtx && typeof apiOrConfig.hookCtx === "object" ? apiOrConfig.hookCtx : {};
  const pluginConfig = pluginConfigFrom(event, apiOrConfig);
  const projectRoot = resolveProjectRoot(pluginConfig);
  const trusted = trustedHookContext(hookCtx, event);
  const bridgeEvent = eventWithTrustedHookContext(event, hookCtx);
  writeDiagnostic(projectRoot, {
    hook: "after_tool_call",
    phase: "called",
    toolName: event.toolName || event.tool || event.name || trusted.toolName || "unknown_tool",
    hasHookCtx: Boolean(hookCtx && Object.keys(hookCtx).length),
    hasCtxSessionKey: Boolean(trusted.sessionKey),
    hookCtxKeys: sanitizeKeys(hookCtx),
    eventKeys: sanitizeKeys(event),
  }, pluginConfig);

  // Only create_orca_run can establish the immutable session/run binding.
  // Older code started a Python subprocess after every tool call and let
  // Python return "not_create_tool". Under five concurrent sessions that
  // foreground cost repeatedly exceeded OpenClaw's hook timeout and could
  // interrupt tool-result persistence.
  const toolName = eventToolName(bridgeEvent, trusted);
  if (toolName === "create_orca_run") {
    const bindResult = await bindSessionRunAfterToolCall(bridgeEvent, apiOrConfig);
    writeDiagnostic(projectRoot, {
      hook: "after_tool_call",
      phase: "session_bind_result",
      action: bindResult && bindResult.action,
      reason: bindResult && bindResult.reason,
      runId: bindResult && bindResult.run_id,
      status: bindResult && bindResult.status,
    }, pluginConfig);
    rememberSessionGuardResult(bridgeEvent, bindResult, pluginConfig);
    if (bindResult && bindResult.action === "bound") clearCapturedUserGoal(bridgeEvent);
  }
  const shouldInspectBackground = eventHasBackgroundTaskEnvelope(bridgeEvent);
  if (shouldInspectBackground) {
    scheduleDetached(() => {
      handleAfterToolCallBackground(bridgeEvent, apiOrConfig).catch((err) => {
        writeDiagnostic(projectRoot, { hook: "after_tool_call", phase: "detached_error", message: diagnosticTail(err && err.message) }, pluginConfig);
      });
    });
  } else {
    writeDiagnostic(projectRoot, {
      hook: "after_tool_call",
      phase: "background_bridge_skipped",
      toolName,
      reason: "no_background_task_envelope",
    }, pluginConfig);
  }
  return undefined;
}

function compactWakeText(value, limit = 240) {
  const text = String(value || "").replace(/\s+/g, " ").trim();
  if (!text || text.length <= limit) return text;
  return `${text.slice(0, Math.max(0, limit - 1))}…`;
}

function deliveryMessage(item) {
  const state = compactWakeText(item.state || item.status || "completed", 40);
  const kind = compactWakeText(item.kind || "background_task", 120);
  const eventType = item.event_type || "terminal";
  const tool = compactWakeText(item.first_tool || item.inspect_tool || "", 120);
  let args = item.inspect_args && typeof item.inspect_args === "object" && !Array.isArray(item.inspect_args)
    ? { ...item.inspect_args }
    : {};
  // New envelopes carry inspect_args. Keep this fallback for bindings created
  // by older builds without changing Session routing.
  if (Object.keys(args).length === 0) {
    const idArg = item.id_arg_name || "task_id";
    args = { [idArg]: item.task_id };
    if (item.run_id) args.run_id = item.run_id;
  }

  if (eventType === "pending_advisory") {
    const reason = item.pending_reasons && typeof item.pending_reasons === "object"
      ? Object.entries(item.pending_reasons).slice(0, 4).map(([name, count]) => `${name}(${count})`).join(",")
      : "";
    return [
      `Remote ORCA PENDING: ${Math.max(0, Number(item.pending_elapsed_seconds) || 0)}s (${item.pending_advisory_number || 1}/${item.pending_advisory_max_count || 1}); submission_id=${compactWakeText(item.submission_id || "unknown", 200)}${reason ? `; reason=${compactWakeText(reason, 240)}` : ""}`,
      tool
        ? `inspection: ${tool}(${compactWakeText(JSON.stringify(args), 720)})`
        : `task_id: ${compactWakeText(item.task_id, 200)}`,
      "advice: decide whether to keep waiting or cancel_orca_remote_submission and choose another node/profile; background took no action.",
    ].filter(Boolean).join("\n");
  }

  if (eventType === "recovery") {
    return [
      `ORCA background monitor ${item.monitor_recovered ? "recovered" : "recovery failed"}: ${kind}`,
      item.background_status ? `background_status: ${item.background_status}` : "",
      item.remote_status ? `remote_status: ${item.remote_status}` : "",
      item.remote_scheduler_status ? `remote_scheduler_status: ${item.remote_scheduler_status}` : "",
      `monitor_recovered: ${item.monitor_recovered ? "yes" : "no"}`,
      item.summary ? `summary: ${compactWakeText(item.summary, 500)}` : "",
      item.error_type ? `error_type: ${compactWakeText(item.error_type, 200)}` : "",
      item.error ? `error: ${compactWakeText(item.error, 1200)}` : "",
      item.monitor_recovered
        ? "next: acknowledge that monitoring has resumed; do not resubmit or call another inspection tool unless the user asks."
        : `next: report the recovery error exactly; do not resubmit the background task automatically.`,
    ].filter(Boolean).join("\n");
  }

  return [
    `ORCA background task ${state}: ${kind}`,
    item.summary ? `summary: ${compactWakeText(item.summary)}` : "",
    item.user_goal ? `user_goal: ${compactWakeText(item.user_goal, 1000)}` : "",
    tool
      ? `inspection: ${tool}(${compactWakeText(JSON.stringify(args), 720)})`
      : `task_id: ${compactWakeText(item.task_id, 200)}`,
  ].filter(Boolean).join("\n");
}

function deliveryBatchMessage(items) {
  const batch = Array.isArray(items) ? items.filter(Boolean) : [];
  if (batch.length === 0) return "";
  if (batch.length === 1) return deliveryMessage(batch[0]);

  const first = batch[0];
  const pendingAdvisoryBatch = batch.every((item) => item.event_type === "pending_advisory");
  const lines = [
    pendingAdvisoryBatch
      ? `ORCA remote calculations remain Slurm PENDING: ${batch.length} submissions`
      : `ORCA background updates ready: ${batch.length} tasks`,
    !pendingAdvisoryBatch && first.user_goal ? `user_goal: ${compactWakeText(first.user_goal, 1000)}` : "",
  ].filter(Boolean);
  let included = 0;
  for (const item of batch) {
    const state = compactWakeText(item.state || item.status || "completed", 40);
    const kind = compactWakeText(item.kind || "background_task", 120);
    const detail = item.event_type === "pending_advisory"
      ? ""
      : item.summary ? ` — ${compactWakeText(item.summary, 180)}` : "";
    const entry = [];
    if (item.event_type === "pending_advisory") {
      const tool = compactWakeText(item.first_tool || item.inspect_tool || "", 120);
      entry.push(
        `- ${compactWakeText(item.submission_id || item.task_id, 160)}: ${Math.max(0, Number(item.pending_elapsed_seconds) || 0)}s (${item.pending_advisory_number || 1}/${item.pending_advisory_max_count || 1}); ${tool ? `inspection=${tool}(${compactWakeText(JSON.stringify(item.inspect_args || {}), 300)})` : `task_id=${item.task_id}`}`,
      );
    } else if (item.event_type === "recovery") {
      entry.push(`- ${state}: ${kind}${detail}`);
      if (item.error) entry.push(`  error: ${compactWakeText(item.error, 300)}`);
    } else {
      entry.push(`- ${state}: ${kind}${detail}`);
      let args = item.inspect_args && typeof item.inspect_args === "object" && !Array.isArray(item.inspect_args)
        ? { ...item.inspect_args }
        : {};
      if (Object.keys(args).length === 0) {
        const idArg = item.id_arg_name || "task_id";
        args = { [idArg]: item.task_id };
        if (item.run_id) args.run_id = item.run_id;
      }
      const tool = compactWakeText(item.first_tool || item.inspect_tool || "", 120);
      entry.push(tool
        ? `  inspection: ${tool}(${compactWakeText(JSON.stringify(args), 360)})`
        : `  task_id: ${item.task_id}`);
    }
    lines.push(...entry);
    included += 1;
  }
  lines.push(pendingAdvisoryBatch
    ? "Decide whether to keep waiting or cancel_orca_remote_submission and choose another node/profile; background took no action."
    : "Continue the user's task using the completed evidence; inspect only the results needed for the next decision.");
  const message = lines.join("\n");
  if (included !== batch.length || message.length > 6000) {
    throw new Error("completion delivery batch exceeds its bounded message size");
  }
  return message;
}

function deliveryGroups(deliveries) {
  const grouped = new Map();
  for (const item of Array.isArray(deliveries) ? deliveries : []) {
    if (!item || !item.sessionKey || !item.task_id) continue;
    const key = JSON.stringify([
      String(item.sessionKey),
      String(item.sessionId || ""),
      String(item.agentId || ""),
      String(item.event_type || "terminal"),
    ]);
    const batches = grouped.get(key) || [];
    let batch = batches[batches.length - 1];
    if (!batch || batch.length >= MAX_COMPLETION_ITEMS_PER_WAKE) {
      batch = [];
      batches.push(batch);
    }
    batch.push(item);
    grouped.set(key, batches);
  }
  return Array.from(grouped.values()).flat();
}

async function sendGatewayCompletion(api, item, message, pluginConfig) {
  const gateway = openClawGatewayConfig(api, pluginConfig);
  const bg = backgroundWakeConfig(pluginConfig);
  const notifyTimeoutMs = Math.min(120000, Math.max(10000, bg.connectTimeoutMs + bg.requestTimeoutMs + 5000));
  const notify = await runPythonModule(
    "orca_openclaw.core.openclaw_gateway_session_notify",
    ["--stdin-json"],
    {
      gateway,
      item,
      key: item.sessionKey,
      message,
      idempotencyKey: item.idempotency_key || `orca-bg:${item.task_id}:${item.state}`,
      deferWhenSessionBusy: bg.deferWhenSessionBusy,
    },
    pluginConfig,
    { timeoutMs: notifyTimeoutMs }
  );
  if (notify && notify.ok) {
    return {
      ok: true,
      mode: "gateway_sessions_send",
      debug: {
        runId: notify.runId || null,
        messageSeq: notify.messageSeq || null,
        gatewayUrl: gateway.url,
        describeStatus: notify.describeStatus || null,
      },
    };
  }
  return {
    ok: false,
    deferred: Boolean(notify && notify.deferred),
    reason: (notify && notify.reason) || "gateway_sessions_send_failed",
    debug: notify || null,
  };
}

async function requestSessionWake(api, items, pluginConfig) {
  const batch = Array.isArray(items) ? items.filter(Boolean) : [items].filter(Boolean);
  const first = batch[0];
  if (!first) return { ok: false, reason: "empty_delivery_batch" };
  const digest = crypto.createHash("sha256")
    .update(batch.map((item) => String(item.idempotency_key || item.task_id || "")).sort().join("\n"))
    .digest("hex")
    .slice(0, 24);
  const batchItem = {
    ...first,
    idempotency_key: batch.length === 1
      ? first.idempotency_key
      : `orca-bg-batch:${digest}`,
  };
  return sendGatewayCompletion(api, batchItem, deliveryBatchMessage(batch), pluginConfig);
}

async function markWakeAttempt(item, pluginConfig, error, deliveryMode = "gateway_sessions_send", debug = null) {
  const args = ["--mark-delivered", "--task-id", String(item.task_id || "")];
  if (item.run_id) args.push("--run-id", String(item.run_id));
  args.push("--delivery-mode", deliveryMode);
  args.push("--event-type", String(item.event_type || "terminal"));
  if (item.notification_id) args.push("--notification-id", String(item.notification_id));
  if (item.event_type === "pending_advisory") {
    if (item.pending_since) args.push("--pending-since", String(item.pending_since));
    args.push("--pending-advisory-number", String(item.pending_advisory_number || 0));
  }
  if (error) args.push("--error", String(error));
  if (debug) args.push("--debug-json", JSON.stringify(debug));
  const bg = backgroundWakeConfig(pluginConfig);
  return runPythonModule(
    "orca_openclaw.core.openclaw_background_wake_bridge",
    args,
    {},
    pluginConfig,
    { timeoutMs: bg.stateUpdateTimeoutMs }
  );
}

async function scanAndDeliver(api, pluginConfig) {
  const state = wakeState();
  if (state.running) return;
  state.running = true;
  const bindingRevision = Number(state.bindingRevision || 0);
  const projectRoot = resolveProjectRoot(pluginConfig);
  const bg = backgroundWakeConfig(pluginConfig);
  try {
    const scan = await runPythonModule(
      "orca_openclaw.core.openclaw_background_wake_bridge",
      ["--scan"],
      {},
      pluginConfig,
      { timeoutMs: bg.scanTimeoutMs }
    );
    writeDiagnostic(projectRoot, {
      hook: "background_wake",
      phase: "scan_result",
      count: scan && scan.count,
      bindingCount: scan && scan.binding_count,
      activeCount: scan && scan.active_count,
      terminalCount: scan && scan.terminal_count,
      deliveredCount: scan && scan.delivered_count,
      hasPending: scan && scan.has_pending,
      reason: scan && scan.reason,
    }, pluginConfig);
    if (
      scan &&
      scan.has_pending === false &&
      !scan.skipped &&
      bg.stopWhenIdle &&
      Number(state.bindingRevision || 0) === bindingRevision
    ) {
      stopBackgroundWakeWatcher(pluginConfig, "idle");
      return;
    }
    const deliveries = (scan && Array.isArray(scan.deliveries)) ? scan.deliveries : [];
    const handledSessionKeys = new Set();
    for (const batch of deliveryGroups(deliveries)) {
      const item = batch[0];
      if (handledSessionKeys.has(item.sessionKey)) {
        writeDiagnostic(projectRoot, {
          hook: "background_wake",
          phase: "wake_deferred_same_scan",
          task_id: item.task_id,
          sessionKey: item.sessionKey,
          reason: "different_binding_for_same_session_deferred",
        }, pluginConfig);
        continue;
      }
      const wake = await requestSessionWake(api, batch, pluginConfig);
      const deferredBusy = Boolean(wake && wake.deferred && wake.reason === "session_busy_deferred");
      writeDiagnostic(projectRoot, {
        hook: "background_wake",
        phase: deferredBusy ? "wake_deferred_busy" : "wake_scheduled",
        task_id: item.task_id,
        wakeMode: wake.mode,
        wakeOk: wake.ok,
        wakeReason: wake.reason,
        wakeDebug: wake.debug || wake,
      }, pluginConfig);
      if (deferredBusy) {
        // Durable task remains undelivered. The scanner retries on a later tick
        // after sessions.describe reports the conversation idle. Avoid probing
        // the same busy session again for additional callbacks in this scan.
        handledSessionKeys.add(item.sessionKey);
        continue;
      }
      if (wake.ok) handledSessionKeys.add(item.sessionKey);
      const deliveryMode = wake.ok ? "gateway_sessions_send" : "gateway_sessions_send_failed";
      for (const deliveredItem of batch) {
        await markWakeAttempt(deliveredItem, pluginConfig, wake.ok ? null : wake.reason || "wake_failed", deliveryMode, wake.debug || null);
      }
    }
  } catch (err) {
    writeDiagnostic(projectRoot, { hook: "background_wake", phase: "scan_exception", message: err && err.message }, pluginConfig);
  } finally {
    wakeState().running = false;
  }
}

function startBackgroundWakeWatcher(api, pluginConfig, reason = "explicit") {
  const bg = backgroundWakeConfig(pluginConfig);
  const projectRoot = resolveProjectRoot(pluginConfig);
  if (!bg.enabled) {
    writeDiagnostic(projectRoot, { hook: "background_wake", phase: "disabled", reason }, pluginConfig);
    return;
  }
  const state = wakeState();
  if (state.timer) {
    writeDiagnostic(projectRoot, { hook: "background_wake", phase: "already_running", reason }, pluginConfig);
    return;
  }
  writeDiagnostic(projectRoot, { hook: "background_wake", phase: "start", reason, pollIntervalMs: bg.pollIntervalMs, backgroundWake: bg }, pluginConfig);
  state.timer = setInterval(() => scanAndDeliver(api, pluginConfig), bg.pollIntervalMs);
  if (state.timer && typeof state.timer.unref === "function") state.timer.unref();
  scanAndDeliver(api, pluginConfig);
}

function stopBackgroundWakeWatcher(pluginConfig, reason = "explicit") {
  const projectRoot = resolveProjectRoot(pluginConfig || {});
  const state = wakeState();
  if (state.timer) {
    clearInterval(state.timer);
    state.timer = null;
    writeDiagnostic(projectRoot, { hook: "background_wake", phase: "stop", reason }, pluginConfig || {});
  }
}

function register(api) {
  const pluginConfig =
    (api && api.pluginConfig) ||
    (api && api.config && api.config.plugins && api.config.plugins.entries && api.config.plugins.entries[PLUGIN_ID] && api.config.plugins.entries[PLUGIN_ID].config) ||
    {};
  const timeoutMs = boundedNumber(pluginConfig.timeoutMs, 15000, 100, 120000);
  const projectRoot = resolveProjectRoot(pluginConfig);
  const registrationMode = api && api.registrationMode ? String(api.registrationMode) : "unknown";
  writeDiagnostic(projectRoot, {
    hook: "register",
    phase: "called",
    hasProjectRoot: Boolean(pluginConfig.projectRoot),
    timeoutMs,
    registrationMode,
    rootDir: api && api.rootDir ? String(api.rootDir) : null,
    source: api && api.source ? String(api.source) : null,
  }, pluginConfig);

  // OpenClaw may evaluate plugin entries during discovery/tool-discovery.
  // That is not the live gateway event bus. Register runtime hooks only in
  // full mode; otherwise the logs are misleading and the handlers never fire.
  if (registrationMode !== "full") {
    writeDiagnostic(projectRoot, {
      hook: "register",
      phase: "skip_non_full_registration_mode",
      registrationMode,
      reason: "runtime_hooks_require_full_mode",
    }, pluginConfig);
    return;
  }

  const beforeToolHandler = async (...args) => {
    const { event, hookCtx } = normalizeHookArgs(args);
    return beforeToolCall(eventWithTrustedHookContext(event, hookCtx), { pluginConfig, config: api && api.config, hookCtx });
  };
  const agentTurnPrepareHandler = (...args) => {
    const { event, hookCtx } = normalizeHookArgs(args);
    const capture = captureUserGoalFromTurn(event, hookCtx);
    writeDiagnostic(projectRoot, {
      hook: "agent_turn_prepare",
      phase: capture.captured ? "user_goal_captured" : "capture_skipped",
      reason: capture.reason,
      sessionHash: capture.sessionHash,
      promptBytes: capture.promptBytes,
    }, pluginConfig);
    // Observation only: returning no contribution leaves the model prompt
    // byte-for-byte under OpenClaw's existing prompt construction.
    return undefined;
  };
  const messageReceivedHandler = (...args) => {
    const { event, hookCtx } = normalizeHookArgs(args);
    const prompt = typeof event.content === "string" ? event.content : "";
    const capture = captureUserGoalText(prompt, event, hookCtx);
    writeDiagnostic(projectRoot, {
      hook: "message_received",
      phase: capture.captured ? "user_goal_captured" : "capture_skipped",
      reason: capture.reason,
      sessionHash: capture.sessionHash,
      promptBytes: capture.promptBytes,
    }, pluginConfig);
    return undefined;
  };
  const afterHandler = async (...args) => {
    const { event, hookCtx, argSummaries } = normalizeHookArgs(args);
    writeDiagnostic(projectRoot, { hook: "after_tool_call", phase: "handler_args", argSummaries }, pluginConfig);
    return afterToolCall(event, { pluginConfig, config: api && api.config, api, hookCtx });
  };
  const startHandler = async () => {
    const bg = backgroundWakeConfig(pluginConfig);
    writeDiagnostic(projectRoot, { hook: "background_wake", phase: "gateway_start", startOnRegister: bg.startOnRegister, backgroundWake: bg }, pluginConfig);
    if (bg.startOnRegister) startBackgroundWakeWatcher(api, pluginConfig, "gateway_start");
  };
  const stopHandler = async () => stopBackgroundWakeWatcher(pluginConfig, "gateway_stop");
  const agentEndHandler = (...args) => {
    const { event, hookCtx, argSummaries } = normalizeHookArgs(args);
    writeDiagnostic(projectRoot, { hook: "agent_end", phase: "handler_args", argSummaries }, pluginConfig);
    clearCapturedUserGoal(eventWithTrustedHookContext(event, hookCtx));
    return undefined;
  };
  const resetHandler = async (...args) => {
    const { event, hookCtx } = normalizeHookArgs(args);
    const trustedEvent = eventWithTrustedHookContext(event, hookCtx);

    // OpenClaw `before_reset` is an Agent/session-context lifecycle boundary,
    // not reliable evidence that the user conversation/session has ended.
    // Background completion wakes and context resets may pass through this
    // hook while the same OpenClaw session must continue using its existing
    // ORCA run. Releasing the durable session_binding.json here caused long
    // jobs to wake into "This session has no ORCA run" and stranded all
    // already-completed artifacts. Clear only the in-memory fast-path cache;
    // the durable immutable session->run binding remains valid for the session.
    clearSessionGuardCache(trustedEvent, pluginConfig, "before_reset");
    writeDiagnostic(projectRoot, {
      hook: "before_reset",
      phase: "durable_binding_preserved",
      reason: "before_reset_is_not_session_end",
    }, pluginConfig);
    return undefined;
  };
  const sessionEndHandler = async (...args) => {
    const { event, hookCtx } = normalizeHookArgs(args);
    if (!event || event.reason !== "deleted") return undefined;
    const sessionKey = event.sessionKey || (hookCtx && hookCtx.sessionKey);
    if (!sessionKey) return undefined;
    clearCapturedUserGoal(eventWithTrustedHookContext(event, hookCtx));
    const outcome = await runPythonModule(
      "orca_openclaw.core.openclaw_background_wake_bridge",
      ["--suppress-deleted-session", "--session-key", String(sessionKey)],
      {},
      pluginConfig,
      { timeoutMs: Math.min(120000, Math.max(15000, timeoutMs)) }
    );
    clearSessionGuardCache({ trustedContext: { sessionKey } }, pluginConfig, "session_deleted");
    writeDiagnostic(projectRoot, {
      hook: "session_end",
      phase: "deleted_session_suppressed",
      sessionKey,
      outcome,
    }, pluginConfig);
    return undefined;
  };

  writeDiagnostic(projectRoot, { hook: "register", phase: "api_shape", ...describeRegisterApi(api) }, pluginConfig);

  const hookCandidates = hookApiCandidates(api);
  if (!hookCandidates.length) {
    writeDiagnostic(projectRoot, { hook: "register", phase: "no_hook_api" }, pluginConfig);
    return;
  }

  // Some OpenClaw discovery/reload paths can call register() more than once
  // with the same live hook bus. Guard the bus itself, not just the plugin
  // module instance, so every hook is installed at most once per Gateway.
  const registrationTarget = hookCandidates[0].target;
  if (registrationTarget && (typeof registrationTarget === "object" || typeof registrationTarget === "function")) {
    const registered = registeredHookApis();
    if (registered.has(registrationTarget)) {
      writeDiagnostic(projectRoot, { hook: "register", phase: "duplicate_live_hook_bus_skipped" }, pluginConfig);
      return;
    }
    registered.add(registrationTarget);
  }

  const turnPrepareOk = registerTypedHook(projectRoot, pluginConfig, api, "agent_turn_prepare", agentTurnPrepareHandler, { priority: 100, timeoutMs });
  const messageReceivedOk = registerTypedHook(projectRoot, pluginConfig, api, "message_received", messageReceivedHandler, { priority: 100, timeoutMs });
  const beforeToolOk = registerTypedHook(projectRoot, pluginConfig, api, "before_tool_call", beforeToolHandler, { priority: 100, timeoutMs });
  const afterOk = registerTypedHook(projectRoot, pluginConfig, api, "after_tool_call", afterHandler, { priority: 50, timeoutMs });
  const agentEndOk = registerTypedHook(projectRoot, pluginConfig, api, "agent_end", agentEndHandler, { priority: 50, timeoutMs: Math.min(30000, timeoutMs) });
  const startOk = registerTypedHook(projectRoot, pluginConfig, api, "gateway_start", startHandler, { priority: 50, timeoutMs });
  const stopOk = registerTypedHook(projectRoot, pluginConfig, api, "gateway_stop", stopHandler, { priority: 50, timeoutMs });
  const resetOk = registerTypedHook(projectRoot, pluginConfig, api, "before_reset", resetHandler, { priority: 100, timeoutMs });
  const sessionEndOk = registerTypedHook(projectRoot, pluginConfig, api, "session_end", sessionEndHandler, { priority: 100, timeoutMs: Math.min(120000, Math.max(15000, timeoutMs)) });
  writeDiagnostic(projectRoot, { hook: "register", phase: "complete", message_received: messageReceivedOk, agent_turn_prepare: turnPrepareOk, before_tool_call: beforeToolOk, after_tool_call: afterOk, agent_end: agentEndOk, before_reset: resetOk, session_end: sessionEndOk, gateway_start: startOk, gateway_stop: stopOk }, pluginConfig);
}

module.exports = {
  id: PLUGIN_ID,
  name: "ORCA Session Boundary and Background Wake",
  description: "Enforces one ORCA run per OpenClaw session and delivers background completions plus bounded remote-pending advisories.",
  configSchema,
  register,
  _test: {
    normalizeToolName,
    eventHasBackgroundTaskEnvelope,
    cachedBeforeToolDecision,
    rememberSessionGuardResult,
    clearSessionGuardCache,
    registerTypedHook,
    registeredHookApis,
    sessionGuardState,
    userGoalCaptureState,
    captureUserGoalFromTurn,
    capturedUserGoalForCreate,
    clearCapturedUserGoal,
    standaloneCreateParamsWithCapturedGoal,
    loadSessionRunPolicy,
    deliveryMessage,
    deliveryBatchMessage,
    deliveryGroups,
  },
};
