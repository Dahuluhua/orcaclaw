#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


DEFAULT_CONFIG_PATH = Path.home() / ".openclaw" / "openclaw.json"
WORKFLOW_PLUGIN_ID = "orca-workflow-context"

WORKFLOW_PLUGIN_ENTRY = "./index.js"
MCP_SERVER_ID = "orca"
DEFAULT_WORKFLOW_HOOK_TIMEOUT_MS = 15000
DEFAULT_WORKFLOW_SESSION_CACHE_TTL_MS = 3600000
DEFAULT_BACKGROUND_WAKE_POLL_MS = 15000
DEFAULT_BACKGROUND_WAKE_SCAN_TIMEOUT_MS = 60000
DEFAULT_BACKGROUND_WAKE_STATE_UPDATE_TIMEOUT_MS = 15000
MCP_CONNECT_TIMEOUT_SECONDS = 120
MCP_SESSION_IDLE_TTL_MS = 30 * 60 * 1000

# This installer is intentionally ORCA-exclusive rather than a compatibility
# installer. Before invoking any OpenClaw CLI command, remove known Lab,
# PaperQA, and older cross-project entries so stale paths or plugin ids cannot
# be revalidated or rediscovered during `plugins install/enable`.
LEGACY_PLUGIN_IDS = {
    "lab-background-wake",
    "lab-workflow-context",
    "paperqa-workflow-context",
}
PERSISTED_LEGACY_PLUGIN_IDS = {"lab-background-wake"}
LEGACY_MCP_SERVER_IDS = {
    "lab",
    "paperqa",
}
MANAGED_PATH_MARKERS = (
    "orca_workflow_agent",
    "lab_openclaw",
    "paperqa_openclaw",
    "openclaw_autogen_protocol",
)


def read_skill_name(skill_md: Path) -> str:
    """
    Read skill name from SKILL.md frontmatter.

    Expected format:

    ---
    name: orca
    description: ...
    ---
    """

    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()

    # Prefer YAML frontmatter.
    if lines and lines[0].strip() == "---":
        for line in lines[1:]:
            stripped = line.strip()

            if stripped == "---":
                break

            match = re.match(r"^name\s*:\s*(.+?)\s*$", stripped)
            if match:
                raw = match.group(1).strip()

                # Remove simple surrounding quotes.
                if (
                    len(raw) >= 2
                    and raw[0] == raw[-1]
                    and raw[0] in {"'", '"'}
                ):
                    raw = raw[1:-1].strip()

                if not raw:
                    raise ValueError(f"Empty skill name in {skill_md}")

                return raw

    raise ValueError(
        f"Could not find frontmatter name in {skill_md}. "
        "Expected a line like: name: your-skill-name"
    )


def discover_project_skills(skills_dir: Path) -> list[str]:
    """
    Discover all OpenClaw skills under project_root/skills.

    This scans recursively for SKILL.md, so both of these work:

      skills/orca/SKILL.md
      skills/some_group/my_skill/SKILL.md

    The returned names come from each SKILL.md frontmatter, not directory names.
    """

    if not skills_dir.exists():
        raise FileNotFoundError(f"Skills directory does not exist: {skills_dir}")

    skill_files = sorted(skills_dir.rglob("SKILL.md"))
    if not skill_files:
        raise FileNotFoundError(f"No SKILL.md files found under: {skills_dir}")

    names: list[str] = []
    seen: dict[str, Path] = {}

    for skill_md in skill_files:
        name = read_skill_name(skill_md)

        if name in seen:
            raise ValueError(
                "Duplicate skill name found:\n"
                f"  name: {name}\n"
                f"  first: {seen[name]}\n"
                f"  second: {skill_md}"
            )

        seen[name] = skill_md
        names.append(name)

    return sorted(names)


def ensure_list_contains(items: list[Any], value: str) -> None:
    if value not in items:
        items.append(value)


def is_managed_project_path(value: Any, *, kind: str) -> bool:
    """Return True for ORCA/Lab/PaperQA paths managed by this installer family.

    ORCA-exclusive installation removes old ORCA copies as well as Lab and
    PaperQA project paths. This prevents a renamed/deleted project tree from
    surviving in OpenClaw config and prevents mixed plugin/skill discovery.
    """

    if not isinstance(value, str):
        return False
    s = value.replace("\\", "/").lower()
    has_project_marker = any(marker in s for marker in MANAGED_PATH_MARKERS)
    if kind == "plugin":
        known_plugin_ids = {WORKFLOW_PLUGIN_ID, *LEGACY_PLUGIN_IDS}
        has_known_plugin_dir = any(f"/{plugin_id}" in s for plugin_id in known_plugin_ids)
        return "/openclaw_plugins" in s and (has_project_marker or has_known_plugin_dir)
    if kind == "skill":
        return has_project_marker and (s.endswith("/skills") or "/skills/" in s)
    return False


def reset_managed_paths(items: list[Any], *, current_values: list[str], kind: str) -> list[str]:
    """Remove stale/missing managed paths and append current existing paths.

    This intentionally does more than append. The previous installer accumulated
    paths from every copied project version, which later made OpenClaw fail with
    "plugin path not found" as soon as an old folder was renamed or deleted.
    """

    out: list[str] = []
    current_norm = {str(Path(v).expanduser().resolve()) for v in current_values}

    for raw in items:
        if not isinstance(raw, str) or not raw.strip():
            continue
        p = Path(raw).expanduser()

        # Drop old ORCA/Lab/PaperQA paths. Current ORCA paths are re-added below.
        if is_managed_project_path(raw, kind=kind):
            try:
                raw_norm = str(p.resolve())
            except Exception:
                raw_norm = str(p)
            if raw_norm not in current_norm:
                continue

        # OpenClaw 2026.6.x treats missing plugin load paths as config errors.
        # Missing skills paths are also unsafe because they silently mix versions.
        if not p.exists():
            continue

        resolved = str(p.resolve())
        if resolved not in out:
            out.append(resolved)

    for value in current_values:
        p = Path(value).expanduser()
        if p.exists():
            resolved = str(p.resolve())
            if resolved not in out:
                out.append(resolved)

    return out


def clean_legacy_entries(config: dict[str, Any]) -> None:
    """Keep known non-ORCA project plugins out of this ORCA runtime."""

    mcp = config.setdefault("mcp", {})
    servers = mcp.setdefault("servers", {})
    if isinstance(servers, dict):
        for server_id in sorted(LEGACY_MCP_SERVER_IDS):
            servers.pop(server_id, None)

    plugins = config.setdefault("plugins", {})
    entries = plugins.setdefault("entries", {})
    if isinstance(entries, dict):
        for plugin_id in sorted(LEGACY_PLUGIN_IDS):
            entries.pop(plugin_id, None)

    allow = plugins.get("allow")
    if isinstance(allow, list):
        plugins["allow"] = [item for item in allow if item not in LEGACY_PLUGIN_IDS]

    # A linked plugin may still be discovered through OpenClaw's persisted
    # global registry after its local config entry/path is removed.  Denying it
    # here isolates this ORCA config without uninstalling or changing the other
    # project's source tree or registry record.
    deny = plugins.setdefault("deny", [])
    if isinstance(deny, list):
        deny[:] = [
            item
            for item in deny
            if item not in LEGACY_PLUGIN_IDS or item in PERSISTED_LEGACY_PLUGIN_IDS
        ]
        for plugin_id in sorted(PERSISTED_LEGACY_PLUGIN_IDS):
            ensure_list_contains(deny, plugin_id)

    load = plugins.setdefault("load", {})
    paths = load.setdefault("paths", [])
    if isinstance(paths, list):
        load["paths"] = reset_managed_paths(paths, current_values=[], kind="plugin")

    skills = config.setdefault("skills", {})
    skill_load = skills.setdefault("load", {})
    extra_dirs = skill_load.setdefault("extraDirs", [])
    if isinstance(extra_dirs, list):
        skill_load["extraDirs"] = reset_managed_paths(
            extra_dirs,
            current_values=[],
            kind="skill",
        )


def read_json_file(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return {}
    data = json.loads(text)
    if not isinstance(data, dict):
        raise ValueError(f"Expected JSON object in {path}")
    return data


def write_json_file(path: Path, data: dict[str, Any], *, dry_run: bool = False) -> None:
    if dry_run:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read_workflow_plugin_manifest(project_root: Path) -> tuple[Path, dict[str, Any]]:
    plugin_dir = project_root.resolve() / "openclaw_plugins" / WORKFLOW_PLUGIN_ID
    manifest_path = plugin_dir / "openclaw.plugin.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Workflow plugin manifest does not exist: {manifest_path}")
    manifest = read_json_file(manifest_path)
    if "configSchema" not in manifest:
        raise ValueError(
            f"Workflow plugin manifest is missing configSchema: {manifest_path}\n"
            "Declare plugin config in openclaw.plugin.json instead of hard-coding it in the installer."
        )
    schema = manifest.get("configSchema")
    if not isinstance(schema, dict):
        raise ValueError(f"Workflow plugin configSchema must be a JSON object: {manifest_path}")
    return plugin_dir, manifest


def schema_properties(schema: dict[str, Any]) -> dict[str, dict[str, Any]]:
    raw = schema.get("properties")
    if not isinstance(raw, dict):
        return {}
    return {k: v for k, v in raw.items() if isinstance(k, str) and isinstance(v, dict)}


def schema_allows_additional(schema: dict[str, Any]) -> bool:
    # JSON Schema default is to allow additional properties unless it says false.
    return schema.get("additionalProperties") is not False


def _coerce_config_value(value: Any, prop_schema: dict[str, Any]) -> Any:
    typ = prop_schema.get("type")

    if typ in {"number", "integer"}:
        try:
            number = float(value)
        except (TypeError, ValueError):
            return value
        if typ == "integer":
            number = int(number)
        minimum = prop_schema.get("minimum")
        maximum = prop_schema.get("maximum")
        if isinstance(minimum, (int, float)):
            number = max(number, minimum)
        if isinstance(maximum, (int, float)):
            number = min(number, maximum)
        return int(number) if typ == "integer" else number

    if typ == "boolean" and isinstance(value, str):
        lower = value.strip().lower()
        if lower in {"1", "true", "yes", "on"}:
            return True
        if lower in {"0", "false", "no", "off"}:
            return False

    return value


def _merge_object_defaults(value: Any, prop_schema: dict[str, Any]) -> Any:
    if prop_schema.get("type") != "object":
        return value
    base = prop_schema.get("default") if isinstance(prop_schema.get("default"), dict) else {}
    incoming = value if isinstance(value, dict) else {}
    merged = dict(base)
    props = prop_schema.get("properties") if isinstance(prop_schema.get("properties"), dict) else {}
    allow_extra = prop_schema.get("additionalProperties") is not False
    for key, val in incoming.items():
        if key in props:
            merged[key] = _coerce_config_value(val, props[key])
        elif allow_extra:
            merged[key] = val
    return merged


def build_schema_driven_plugin_config(
    *,
    existing_config: dict[str, Any],
    plugin_manifest: dict[str, Any],
    project_root: Path,
    python_executable: str | None = None,
    workflow_hook_timeout_ms: int = DEFAULT_WORKFLOW_HOOK_TIMEOUT_MS,
    workflow_session_cache_ttl_ms: int = DEFAULT_WORKFLOW_SESSION_CACHE_TTL_MS,
    background_wake_poll_ms: int = DEFAULT_BACKGROUND_WAKE_POLL_MS,
    background_wake_scan_timeout_ms: int = DEFAULT_BACKGROUND_WAKE_SCAN_TIMEOUT_MS,
    background_wake_state_update_timeout_ms: int = DEFAULT_BACKGROUND_WAKE_STATE_UPDATE_TIMEOUT_MS,
    debug_workflow_hook_runtime: bool = False,
) -> dict[str, Any]:
    """Build plugins.entries.<id>.config from the plugin's own configSchema.

    The plugin manifest is the source of truth. The installer only supplies
    values for keys that the manifest explicitly declares, preserves existing
    allowed values, fills schema defaults for missing keys, and removes stale
    keys when additionalProperties is false.
    """

    schema = plugin_manifest.get("configSchema") if isinstance(plugin_manifest.get("configSchema"), dict) else {}
    props = schema_properties(schema)
    allow_extra = schema_allows_additional(schema)

    result: dict[str, Any] = {}

    # Preserve current values first, but only if the plugin schema allows them.
    for key, value in existing_config.items():
        if key in props:
            coerced = _coerce_config_value(value, props[key])
            result[key] = _merge_object_defaults(coerced, props[key])
        elif allow_extra:
            result[key] = value

    # Project-local values supplied by this installer. These are only written
    # if the current plugin version declares them in configSchema.
    proposed: dict[str, Any] = {
        "projectRoot": str(project_root.resolve()),
        "python": python_executable or sys.executable,
        "timeoutMs": int(workflow_hook_timeout_ms),
        "sessionGuardCacheTtlMs": int(workflow_session_cache_ttl_ms),
        "debugHookRuntime": bool(debug_workflow_hook_runtime),
        # Background completion wake uses the verified Gateway RPC path.
        # This plugin has no workflow-memory or prompt-injection configuration.
        # gateway-client/backend -> sessions.describe({key}) ->
        # sessions.send({key, message, idempotencyKey}).  Do not configure
        # openclaw-agent CLI fallback here; that starts a full model turn and
        # can block the dashboard session.
        "backgroundWake": {
            "enabled": True,
            "pollIntervalMs": int(background_wake_poll_ms),
            "startOnRegister": True,
            "stopWhenIdle": True,
            "scanTimeoutMs": int(background_wake_scan_timeout_ms),
            "stateUpdateTimeoutMs": int(background_wake_state_update_timeout_ms),
            "connectTimeoutMs": 10000,
            "requestTimeoutMs": 30000,
            "gatewayUrl": "",
            "openclawConfigPath": "",
            "debug": bool(debug_workflow_hook_runtime),
        },
    }
    for key, value in proposed.items():
        if key in props:
            coerced = _coerce_config_value(value, props[key])
            result[key] = _merge_object_defaults(coerced, props[key])

    # Fill manifest defaults for any declared key that is still missing.
    for key, prop in props.items():
        if key not in result and "default" in prop:
            result[key] = _merge_object_defaults(prop["default"], prop)

    return result


def ensure_workflow_plugin_package(
    project_root: Path,
    *,
    dry_run: bool = False,
) -> tuple[Path, Path, dict[str, Any]]:
    """Make the local workflow plugin installable by OpenClaw 2026.6.x.

    This helper fixes package-level metadata only. It deliberately does not
    rewrite openclaw.plugin.json#configSchema; that schema belongs to the plugin
    and is later used to generate/prune plugins.entries.<id>.config.
    """

    project_root = project_root.resolve()
    plugin_root = project_root / "openclaw_plugins"
    plugin_dir = plugin_root / WORKFLOW_PLUGIN_ID
    index_js = plugin_dir / "index.js"

    if not plugin_dir.exists():
        raise FileNotFoundError(f"Workflow plugin directory does not exist: {plugin_dir}")
    if not index_js.exists():
        raise FileNotFoundError(f"Workflow plugin entry file does not exist: {index_js}")

    manifest_path = plugin_dir / "openclaw.plugin.json"
    manifest = read_json_file(manifest_path)
    if not manifest:
        raise ValueError(f"Workflow plugin manifest is empty or missing: {manifest_path}")

    manifest["id"] = WORKFLOW_PLUGIN_ID
    manifest.setdefault("name", "ORCA Workflow Context Hook")
    manifest.setdefault("version", "0.0.0-local")
    manifest.setdefault(
        "description",
        "Enforces Session-to-run boundaries and delivers background completion callbacks without workflow memory.",
    )
    # Runtime entry belongs in package.json#openclaw.extensions.
    manifest.pop("main", None)
    if "configSchema" not in manifest:
        raise ValueError(
            f"Workflow plugin manifest is missing configSchema: {manifest_path}\n"
            "Add configSchema to the plugin manifest; the installer will read it instead of inventing one."
        )
    if not isinstance(manifest.get("configSchema"), dict):
        raise ValueError(f"Workflow plugin configSchema must be an object: {manifest_path}")
    write_json_file(manifest_path, manifest, dry_run=dry_run)

    package_path = plugin_dir / "package.json"
    package = read_json_file(package_path)
    package["name"] = WORKFLOW_PLUGIN_ID
    package["version"] = manifest.get("version", "0.0.0-local")
    package.setdefault("private", True)
    package["type"] = "commonjs"
    package["main"] = WORKFLOW_PLUGIN_ENTRY

    openclaw_block = package.get("openclaw") if isinstance(package.get("openclaw"), dict) else {}
    openclaw_block["extensions"] = [WORKFLOW_PLUGIN_ENTRY]
    # The workflow plugin is an extension that registers hooks from register().
    # Do not also expose it through package.json#openclaw.hooks: legacy hook-pack
    # loading can double-register after_tool_call and cause duplicate watchers.
    openclaw_block.pop("hooks", None)
    package["openclaw"] = openclaw_block
    write_json_file(package_path, package, dry_run=dry_run)

    return plugin_root, plugin_dir, manifest


def run_openclaw_command(
    args: list[str],
    *,
    openclaw_bin: str = "openclaw",
    disable_persisted_plugin_registry: bool = False,
) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    if disable_persisted_plugin_registry:
        env["OPENCLAW_DISABLE_PERSISTED_PLUGIN_REGISTRY"] = "1"
    return subprocess.run(
        [openclaw_bin, *args],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        env=env,
        check=False,
    )


def install_or_link_workflow_plugin(
    plugin_dir: Path,
    *,
    openclaw_bin: str = "openclaw",
    disable_persisted_plugin_registry: bool = True,
    verbose: bool = True,
) -> bool:
    """Best-effort link install for the workflow plugin.

    The config patch alone can enable an already-indexed plugin. This command
    updates OpenClaw's plugin registry/install record so future gateway starts do
    not see a stale broken plugin manifest.
    """

    if not shutil.which(openclaw_bin):
        if verbose:
            print(f"OpenClaw CLI not found on PATH: {openclaw_bin!r}; skipped plugin link install.")
        return False

    commands = [
        ["plugins", "install", "-l", str(plugin_dir)],
        ["plugins", "enable", WORKFLOW_PLUGIN_ID],
        ["plugins", "registry", "--refresh"],
    ]

    ok = True
    for command in commands:
        result = run_openclaw_command(
            command,
            openclaw_bin=openclaw_bin,
            disable_persisted_plugin_registry=disable_persisted_plugin_registry,
        )
        if verbose:
            print()
            print(f"$ {openclaw_bin} {' '.join(command)}")
            if result.stdout.strip():
                print(result.stdout.rstrip())
        if result.returncode != 0:
            ok = False
            # If the install command says already installed, enable/refresh may still be useful.
            if "already" not in result.stdout.lower():
                break
    return ok


def merge_config(
    config: dict[str, Any],
    project_root: Path,
    *,
    strict_skill_whitelist: bool = True,
    configure_tools: bool = True,
    enable_workflow_hook: bool = False,
    workflow_plugin_manifest: dict[str, Any] | None = None,
    python_executable: str | None = None,
    workflow_hook_timeout_ms: int = DEFAULT_WORKFLOW_HOOK_TIMEOUT_MS,
    workflow_session_cache_ttl_ms: int = DEFAULT_WORKFLOW_SESSION_CACHE_TTL_MS,
    background_wake_poll_ms: int = DEFAULT_BACKGROUND_WAKE_POLL_MS,
    background_wake_scan_timeout_ms: int = DEFAULT_BACKGROUND_WAKE_SCAN_TIMEOUT_MS,
    background_wake_state_update_timeout_ms: int = DEFAULT_BACKGROUND_WAKE_STATE_UPDATE_TIMEOUT_MS,
    debug_workflow_hook_runtime: bool = False,
) -> dict[str, Any]:
    project_root = project_root.resolve()
    skills_dir = project_root / "skills"
    skills_dir_str = str(skills_dir)
    
    output_root = project_root / "outputs"

    project_skill_names = discover_project_skills(skills_dir)

    # ORCA-exclusive mode: remove known Lab/PaperQA identities and all stale
    # project-family paths before writing the current ORCA structure.
    clean_legacy_entries(config)

    # ---------------------------------------------------------------------
    # agents
    # ---------------------------------------------------------------------
    agents = config.setdefault("agents", {})
    defaults = agents.setdefault("defaults", {})

    # ORCA-exclusive mode always points the agent workspace at this project.
    defaults["workspace"] = str(output_root)

    # Do not seed OpenClaw's generic bootstrap files. The project-owned
    # outputs/AGENTS.md is intentionally injected on every turn so the agent's
    # execution contract remains visible during long calculation sessions.
    defaults.setdefault("skipBootstrap", True)
    defaults["contextInjection"] = "always"

    # 严格模式：只允许项目 skills。
    # 这样可以屏蔽 ~/.openclaw/plugin-skills、~/.openclaw/skills、bundled skills 等其他来源。
    if strict_skill_whitelist:
        defaults["skills"] = project_skill_names
    else:
        # 宽松模式：不设置 agent skill 白名单。
        # 新增 skill 后只要 OpenClaw 能 watch/重新加载 extraDirs，就不需要更新白名单。
        defaults.pop("skills", None)

    # ---------------------------------------------------------------------
    # skills
    # ---------------------------------------------------------------------
    skills = config.setdefault("skills", {})

    # 屏蔽 OpenClaw bundled 默认 skills。
    # 你的 extraDirs skills 不受这个影响。
    skills["allowBundled"] = []

    load = skills.setdefault("load", {})
    extra_dirs = load.setdefault("extraDirs", [])
    load["extraDirs"] = reset_managed_paths(
        extra_dirs,
        current_values=[skills_dir_str],
        kind="skill",
    )

    # 保留原来的 skills.entries，不强行删除。
    # 如果你之前禁用了很多 bundled skills，保留它们也没关系。
    skills.setdefault("entries", {})

    # ---------------------------------------------------------------------
    # tools
    # ---------------------------------------------------------------------
    if configure_tools:
        allow = ["read", "orca__*"]

        config["tools"] = {
            "profile": "full",
            "allow": allow,
            "deny": [
                # "group:fs",
                "group:runtime",
                "group:web",
                "group:sessions",
                "group:memory",
                "group:media",
                "group:ui",
                "group:messaging",
                "group:nodes",
                "group:agents",
                # "gateway",
                # "heartbeat_respond",
                "skill_workshop",
                "create_goal",
                "get_goal",
                "update_goal",
                "update_plan",
                # "multi_tool_use.parallel",
            ],
            # Keep model-facing session tools denied above, but ensure the
            # Gateway/session subsystem is configured for same-tree routing.
            # The plugin uses trusted ctx.sessionKey internally; it does not
            # expose group:sessions as a model-callable tool.
            "sessions": {
                "visibility": "tree",
            },
        }
        config["cron"] = {"enabled": False}

    # ---------------------------------------------------------------------
    # mcp
    # ---------------------------------------------------------------------
    mcp = config.setdefault("mcp", {})
    servers = mcp.setdefault("servers", {})

    servers[MCP_SERVER_ID] = {
        "command": python_executable or "python",
        "args": ["-m", "orca_openclaw.tools.server"],
        "cwd": str(project_root),
        "timeout": 900,
        "connectTimeout": MCP_CONNECT_TIMEOUT_SECONDS,
        "env": {
            "ORCA_OPENCLAW_ROOT": str(project_root),
            "THIRD_PARTY_API2": "${THIRD_PARTY_API2}",
            "CLOASE_AI_API": "${CLOASE_AI_API}",
            "OPENALEX_API_KEY": "${OPENALEX_API_KEY}",
        },
    }
    # Chemistry jobs commonly outlive a short chat turn.  Keep the Session's
    # MCP process warm across ordinary background waits instead of forcing a
    # cold Python startup for every completion callback.
    mcp["sessionIdleTtlMs"] = MCP_SESSION_IDLE_TTL_MS

    # ---------------------------------------------------------------------
    # optional OpenClaw plugin hook
    # ---------------------------------------------------------------------
    if enable_workflow_hook:
        _merge_workflow_hook_config(
            config,
            project_root=project_root,
            plugin_manifest=workflow_plugin_manifest,
            python_executable=python_executable,
            workflow_hook_timeout_ms=workflow_hook_timeout_ms,
            workflow_session_cache_ttl_ms=workflow_session_cache_ttl_ms,
            background_wake_poll_ms=background_wake_poll_ms,
            background_wake_scan_timeout_ms=background_wake_scan_timeout_ms,
            background_wake_state_update_timeout_ms=background_wake_state_update_timeout_ms,
            debug_workflow_hook_runtime=debug_workflow_hook_runtime,
        )

    return config


def _merge_workflow_hook_config(
    config: dict[str, Any],
    *,
    project_root: Path,
    plugin_manifest: dict[str, Any] | None = None,
    python_executable: str | None = None,
    workflow_hook_timeout_ms: int = DEFAULT_WORKFLOW_HOOK_TIMEOUT_MS,
    workflow_session_cache_ttl_ms: int = DEFAULT_WORKFLOW_SESSION_CACHE_TTL_MS,
    background_wake_poll_ms: int = DEFAULT_BACKGROUND_WAKE_POLL_MS,
    background_wake_scan_timeout_ms: int = DEFAULT_BACKGROUND_WAKE_SCAN_TIMEOUT_MS,
    background_wake_state_update_timeout_ms: int = DEFAULT_BACKGROUND_WAKE_STATE_UPDATE_TIMEOUT_MS,
    debug_workflow_hook_runtime: bool = False,
) -> None:
    """Enable the local ORCA workflow context plugin without opening official memory/session tools.

    OpenClaw 2026.6.x uses package.json#openclaw.extensions for plugin runtime
    linking and openclaw.plugin.json#configSchema for config validation. This
    function writes only valid config keys; it never writes entries.<id>.path.
    """

    plugin_root = project_root / "openclaw_plugins"
    plugin_dir = plugin_root / WORKFLOW_PLUGIN_ID

    plugins = config.setdefault("plugins", {})
    plugins["enabled"] = True

    if not plugin_root.exists():
        raise FileNotFoundError(f"Workflow plugin root does not exist: {plugin_root}")
    if not plugin_dir.exists():
        raise FileNotFoundError(f"Workflow plugin directory does not exist: {plugin_dir}")

    load = plugins.setdefault("load", {})
    paths = load.setdefault("paths", [])
    # Keep only the parent plugin root in OpenClaw config. Adding both the
    # parent and the concrete plugin directory can make some OpenClaw builds
    # discover/register the same plugin twice, which is especially harmful for
    # background watchers. The CLI link/install step can still use plugin_dir.
    load["paths"] = reset_managed_paths(
        paths,
        current_values=[str(plugin_root)],
        kind="plugin",
    )

    entries = plugins.setdefault("entries", {})
    current = entries.get(WORKFLOW_PLUGIN_ID) if isinstance(entries.get(WORKFLOW_PLUGIN_ID), dict) else {}

    # Important: OpenClaw discovers/links the plugin from load paths and its
    # registry. Keeping this stale key causes config-schema rejection.
    current.pop("path", None)

    existing_entry_config = current.get("config") if isinstance(current.get("config"), dict) else {}
    if plugin_manifest is None:
        _, plugin_manifest = read_workflow_plugin_manifest(project_root)

    entry_config = build_schema_driven_plugin_config(
        existing_config=existing_entry_config,
        plugin_manifest=plugin_manifest,
        project_root=project_root,
        python_executable=python_executable,
        workflow_hook_timeout_ms=workflow_hook_timeout_ms,
        workflow_session_cache_ttl_ms=workflow_session_cache_ttl_ms,
        background_wake_poll_ms=background_wake_poll_ms,
        background_wake_scan_timeout_ms=background_wake_scan_timeout_ms,
        background_wake_state_update_timeout_ms=background_wake_state_update_timeout_ms,
        debug_workflow_hook_runtime=debug_workflow_hook_runtime,
    )

    hooks = current.get("hooks") if isinstance(current.get("hooks"), dict) else {}
    # agent_end is a conversation-access-gated typed hook in OpenClaw 2026.5.x.
    # The plugin uses it only to discard the transient exact-user-goal capture.
    hooks["allowConversationAccess"] = True

    current.update({"enabled": True, "config": entry_config, "hooks": hooks})
    entries[WORKFLOW_PLUGIN_ID] = current

    # If the user's config already uses a restrictive plugin allow-list, append
    # this local plugin. Do not create an allow-list when one is absent.
    allow = plugins.get("allow")
    if isinstance(allow, list):
        ensure_list_contains(allow, WORKFLOW_PLUGIN_ID)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install an ORCA-exclusive OpenClaw configuration."
    )
    parser.add_argument(
        "--project-root",
        default=str(Path(__file__).resolve().parents[1]),
        help="ORCA project root. Default: parent of scripts directory.",
    )
    parser.add_argument(
        "--config",
        default=str(DEFAULT_CONFIG_PATH),
        help=f"OpenClaw config path. Default: {DEFAULT_CONFIG_PATH}",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print updated config without writing config or plugin metadata.",
    )
    parser.add_argument(
        "--loose-skills",
        action="store_true",
        help=(
            "Do not write agents.defaults.skills whitelist. "
            "Only set skills.allowBundled=[] and skills.load.extraDirs. "
            "This is easier, but non-bundled skills from other locations may still appear."
        ),
    )
    parser.add_argument(
        "--no-tool-policy",
        action="store_true",
        help="Do not modify the tools section.",
    )
    hook_group = parser.add_mutually_exclusive_group()
    hook_group.add_argument(
        "--enable-workflow-hook",
        dest="enable_workflow_hook",
        action="store_true",
        default=True,
        help=(
            "Enable the local ORCA Session-boundary/background-wake plugin. "
            "This does not enable OpenClaw official memory or session tools. "
            "Enabled by default."
        ),
    )
    hook_group.add_argument(
        "--disable-workflow-hook",
        dest="enable_workflow_hook",
        action="store_false",
        help="Do not modify the plugins section for the ORCA workflow context hook.",
    )
    parser.add_argument(
        "--no-plugin-metadata-patch",
        action="store_true",
        help="Do not patch package.json metadata. The plugin manifest configSchema is still read for config pruning.",
    )
    parser.add_argument(
        "--link-plugin",
        action="store_true",
        default=False,
        help=(
            "Run `openclaw plugins install -l` for the workflow plugin and "
            "refresh the plugin registry. Disabled by default because "
            "plugins.load.paths points directly at the current project and a "
            "persisted linked copy can become stale or duplicate runtime hooks."
        ),
    )
    parser.add_argument(
        "--no-link-plugin",
        dest="link_plugin",
        action="store_false",
        help="Do not run OpenClaw plugin link/install commands.",
    )
    parser.add_argument(
        "--openclaw-bin",
        default="openclaw",
        help="OpenClaw CLI executable. Default: openclaw.",
    )
    parser.add_argument(
        "--python",
        dest="python_executable",
        default=None,
        help=(
            "Python executable for the ORCA MCP server and plugin bridge. "
            "Default: preserve the configured ORCA executable, or use this installer Python for a new config."
        ),
    )
    parser.add_argument(
        "--workflow-hook-timeout-ms",
        type=int,
        default=DEFAULT_WORKFLOW_HOOK_TIMEOUT_MS,
        help=(
            "Foreground ORCA workflow-hook timeout in milliseconds. "
            f"Default: {DEFAULT_WORKFLOW_HOOK_TIMEOUT_MS}."
        ),
    )
    parser.add_argument(
        "--workflow-session-cache-ttl-ms",
        type=int,
        default=DEFAULT_WORKFLOW_SESSION_CACHE_TTL_MS,
        help=(
            "In-memory session/run guard cache TTL in milliseconds. "
            f"Default: {DEFAULT_WORKFLOW_SESSION_CACHE_TTL_MS}."
        ),
    )
    parser.add_argument(
        "--background-wake-poll-ms",
        type=int,
        default=DEFAULT_BACKGROUND_WAKE_POLL_MS,
        help=(
            "Background completion scan interval in milliseconds. "
            f"Default: {DEFAULT_BACKGROUND_WAKE_POLL_MS}."
        ),
    )
    parser.add_argument(
        "--background-wake-scan-timeout-ms",
        type=int,
        default=DEFAULT_BACKGROUND_WAKE_SCAN_TIMEOUT_MS,
        help=(
            "Timeout for a full background-task scan in milliseconds. "
            f"Default: {DEFAULT_BACKGROUND_WAKE_SCAN_TIMEOUT_MS}."
        ),
    )
    parser.add_argument(
        "--background-wake-state-update-timeout-ms",
        type=int,
        default=DEFAULT_BACKGROUND_WAKE_STATE_UPDATE_TIMEOUT_MS,
        help=(
            "Timeout for background delivery-state writes in milliseconds. "
            f"Default: {DEFAULT_BACKGROUND_WAKE_STATE_UPDATE_TIMEOUT_MS}."
        ),
    )
    parser.add_argument(
        "--debug-workflow-hook-runtime",
        action="store_true",
        help=(
            "Enable verbose hook runtime JSONL diagnostics. Disabled by default "
            "because synchronous diagnostic writes add contention under parallel sessions."
        ),
    )
    parser.add_argument(
        "--no-disable-persisted-plugin-registry",
        dest="disable_persisted_plugin_registry",
        action="store_false",
        default=True,
        help=(
            "Do not set OPENCLAW_DISABLE_PERSISTED_PLUGIN_REGISTRY=1 for the "
            "plugin link/install commands."
        ),
    )

    args = parser.parse_args()

    config_path = Path(args.config).expanduser()
    project_root = Path(args.project_root).expanduser().resolve()
    if not config_path.exists():
        raise FileNotFoundError(f"Config file does not exist: {config_path}")

    plugin_root: Path | None = None
    plugin_dir: Path | None = None
    workflow_plugin_manifest: dict[str, Any] | None = None
    if args.enable_workflow_hook:
        if not args.no_plugin_metadata_patch:
            plugin_root, plugin_dir, workflow_plugin_manifest = ensure_workflow_plugin_package(
                project_root,
                dry_run=args.dry_run,
            )
        else:
            plugin_root = project_root / "openclaw_plugins"
            plugin_dir = plugin_root / WORKFLOW_PLUGIN_ID
            plugin_dir, workflow_plugin_manifest = read_workflow_plugin_manifest(project_root)
            plugin_root = plugin_dir.parent

    data = read_json_file(config_path)
    configured_python = str(
        (((data.get("mcp") or {}).get("servers") or {}).get(MCP_SERVER_ID) or {}).get("command")
        or (((data.get("plugins") or {}).get("entries") or {}).get(WORKFLOW_PLUGIN_ID) or {}).get("config", {}).get("python")
        or ""
    ).strip()
    python_executable = args.python_executable or configured_python or sys.executable

    updated = merge_config(
        data,
        project_root,
        strict_skill_whitelist=not args.loose_skills,
        configure_tools=not args.no_tool_policy,
        enable_workflow_hook=args.enable_workflow_hook,
        workflow_plugin_manifest=workflow_plugin_manifest,
        python_executable=python_executable,
        workflow_hook_timeout_ms=args.workflow_hook_timeout_ms,
        workflow_session_cache_ttl_ms=args.workflow_session_cache_ttl_ms,
        background_wake_poll_ms=args.background_wake_poll_ms,
        background_wake_scan_timeout_ms=args.background_wake_scan_timeout_ms,
        background_wake_state_update_timeout_ms=args.background_wake_state_update_timeout_ms,
        debug_workflow_hook_runtime=args.debug_workflow_hook_runtime,
    )

    if args.dry_run:
        print(json.dumps(updated, ensure_ascii=False, indent=2))
        if args.enable_workflow_hook:
            print()
            print("Dry-run plugin metadata targets:")
            print(f"  - manifest: {project_root / 'openclaw_plugins' / WORKFLOW_PLUGIN_ID / 'openclaw.plugin.json'}")
            print(f"  - package:  {project_root / 'openclaw_plugins' / WORKFLOW_PLUGIN_ID / 'package.json'}")
        return 0

    backup = config_path.with_suffix(
        config_path.suffix + f".bak.{time.strftime('%Y%m%d_%H%M%S')}"
    )
    shutil.copy2(config_path, backup)
    config_path.write_text(
        json.dumps(updated, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    # Run OpenClaw plugin commands only after writing a schema-clean config.
    # The OpenClaw CLI validates ~/.openclaw/openclaw.json before plugin install.
    if args.enable_workflow_hook and args.link_plugin and plugin_dir is not None:
        install_or_link_workflow_plugin(
            plugin_dir,
            openclaw_bin=args.openclaw_bin,
            disable_persisted_plugin_registry=args.disable_persisted_plugin_registry,
        )

        # The CLI may persist a concrete plugin path or revive registry-derived
        # entries. Re-read and normalize once more so the final on-disk config
        # remains ORCA-exclusive and contains only the current managed paths.
        data_after = read_json_file(config_path)
        updated_after = merge_config(
            data_after,
            project_root,
            strict_skill_whitelist=not args.loose_skills,
            configure_tools=not args.no_tool_policy,
            enable_workflow_hook=args.enable_workflow_hook,
            workflow_plugin_manifest=workflow_plugin_manifest,
            python_executable=python_executable,
            workflow_hook_timeout_ms=args.workflow_hook_timeout_ms,
            workflow_session_cache_ttl_ms=args.workflow_session_cache_ttl_ms,
            background_wake_poll_ms=args.background_wake_poll_ms,
            background_wake_scan_timeout_ms=args.background_wake_scan_timeout_ms,
            background_wake_state_update_timeout_ms=args.background_wake_state_update_timeout_ms,
            debug_workflow_hook_runtime=args.debug_workflow_hook_runtime,
        )
        write_json_file(config_path, updated_after)

    skill_names = discover_project_skills(project_root / "skills")

    print()
    print(f"Updated {config_path}")
    print(f"Backup saved to {backup}")
    print()
    print("Project skills:")
    for name in skill_names:
        print(f"  - {name}")
    if args.enable_workflow_hook:
        print()
        print("Workflow hook enabled:")
        print(f"  - plugin root: {plugin_root or project_root / 'openclaw_plugins'}")
        print(f"  - plugin dir:  {plugin_dir or project_root / 'openclaw_plugins' / WORKFLOW_PLUGIN_ID}")
        print(f"  - plugin id:   {WORKFLOW_PLUGIN_ID}")
        print(f"  - plugin python: {python_executable}")
        print(f"  - foreground hook timeout: {args.workflow_hook_timeout_ms} ms")
        print(f"  - session guard cache TTL: {args.workflow_session_cache_ttl_ms} ms")
        print(f"  - background scan interval: {args.background_wake_poll_ms} ms")
        print(f"  - background scan timeout: {args.background_wake_scan_timeout_ms} ms")
        print(f"  - background state-update timeout: {args.background_wake_state_update_timeout_ms} ms")
        print(f"  - verbose hook diagnostics: {args.debug_workflow_hook_runtime}")
        print(f"  - plugin registry link requested: {args.link_plugin}")
        print("  - package.json#openclaw.extensions is ensured.")
        print("  - openclaw.plugin.json#configSchema is read as the config source of truth.")
        print("  - Workflow memory, planning memo, TODO, handoff, and incremental memory writes are removed.")
        print("  - stale Lab/PaperQA plugin entries and managed paths were removed.")
    print()
    print("ORCA-exclusive cleanup:")
    print("  - removed plugin ids: lab-background-wake, lab-workflow-context, paperqa-workflow-context")
    print("  - removed MCP server ids: lab, paperqa")
    print("  - replaced stale ORCA/Lab/PaperQA skill and plugin paths with the current ORCA paths")
    print()
    print("Next check:")
    print("  openclaw config validate")
    print("  openclaw doctor")
    print("  openclaw gateway restart")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
