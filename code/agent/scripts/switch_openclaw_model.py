#!/usr/bin/env python3
"""Generic CloseAI model switcher for the 260905 ORCA experiment family.

TARGET_MODEL may be any exact model ID exposed by the configured
OpenAI-compatible endpoint. This tool keeps the selected profile's 20-route
fallback topology and makes backups before changes. `list` and `probe` make
API requests; `plan` is read-only; `apply` writes only after a successful probe.
"""
from __future__ import annotations
import argparse
import ast
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE = os.environ.get('TARGET_BASE_URL', 'https://api.openai-proxy.org/v1').strip().rstrip('/')
API = 'openai-completions'
LITELLM_PREFIX = 'openai'  # PaperQA currently uses the OpenAI-compatible CloseAI /v1 route
DEFAULT_KEY_ENV = os.environ.get('TARGET_KEY_ENV', 'THIRD_PARTY_API2').strip() or 'THIRD_PARTY_API2'
ALIASES = {
    '260905': '260905',
    '260905-no-retrieval': '260905_no_knowledge_retrieval',
    '260905-no-result-analysis': '260905_no_result_analysis',
}


def fail(message):
    raise RuntimeError(message)


def load_json(path):
    try:
        return json.loads(path.read_text(encoding='utf-8-sig'))
    except FileNotFoundError:
        fail(f'文件不存在：{path}')
    except json.JSONDecodeError as exc:
        fail(f'本脚本要求标准 JSON；不覆盖无法解析的文件：{path} ({exc})')


def json_bytes(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def atomic_write(path, data, mode=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink():
        fail(f'拒绝覆盖符号链接：{path}')
    if mode is None:
        mode = stat.S_IMODE(path.stat().st_mode) if path.exists() else 0o600
    fd, name = tempfile.mkstemp(prefix='.' + path.name + '.', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(name, mode)
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def model_chain(d):
    try:
        obj = d['agents']['defaults']['model']
        chain = [obj['primary'], *obj.get('fallbacks', [])]
    except (KeyError, TypeError):
        fail('缺少 agents.defaults.model.primary / fallbacks，未写入任何配置。')
    if len(chain) != 20 or len(set(chain)) != 20:
        fail(f'预期 1 primary + 19 fallback，实际 {len(chain)} 个候选；请先核对，不自动重建链。')
    if any(not isinstance(r, str) or '/' not in r for r in chain):
        fail('模型引用必须是 provider/model。')
    if len({r.split('/', 1)[0] for r in chain}) != 20:
        fail('本迁移器用于历史上的 20 个独立 provider 别名；检测到重复 provider。')
    return chain


def replace_refs(value, mapping):
    if isinstance(value, str):
        return mapping.get(value, value)
    if isinstance(value, list):
        return [replace_refs(v, mapping) for v in value]
    if isinstance(value, dict):
        result = {}
        for k, v in value.items():
            nk = mapping.get(k, k)
            nv = replace_refs(v, mapping)
            if nk in result and result[nk] != nv:
                fail(f'迁移模型目录键时发生冲突：{nk}')
            result[nk] = nv
        return result
    return value


def check_budget(n, label):
    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        fail(f'{label}={n!r} 必须是正整数；请检查模型预算配置。')
    return n


def migrate_config(source, target, context_window=None, max_tokens=None):
    d = copy.deepcopy(source)
    old_chain = model_chain(d)
    mapping = {r: r.split('/', 1)[0] + '/' + target for r in old_chain}
    providers = d.get('models', {}).get('providers', {})
    summaries = []
    for ref in old_chain:
        provider, old_id = ref.split('/', 1)
        cfg = providers.get(provider)
        if not isinstance(cfg, dict):
            fail(f'主配置缺少 provider：{provider}')
        if not provider.startswith('custom'):
            fail(f'发现非历史 custom provider：{provider}；不自动改变其他供应商。')
        rows = cfg.get('models', [])
        hits = [r for r in rows if r.get('id') == old_id]
        if len(hits) != 1:
            fail(f'{provider} 中模型 {old_id} 定义数不是 1。')
        # Do not rewrite a shared multi-model provider behind the user's back.
        if any(r.get('id') not in {old_id, target} for r in rows):
            fail(f'{provider} 含其他模型；请拆分独立 provider 后再迁移。')
        row = copy.deepcopy(hits[0])
        ctx = check_budget(context_window if context_window is not None else row.get('contextWindow'),
                           f'{provider}.contextWindow')
        out = check_budget(max_tokens if max_tokens is not None else row.get('maxTokens'),
                           f'{provider}.maxTokens')
        if out >= ctx:
            fail(f'{provider}: maxTokens 必须小于 contextWindow，给输入留出空间。')
        row.update(id=target, name=target, contextWindow=ctx, maxTokens=out)
        # Do not silently change thinking mode or input modalities during an experiment.
        # Remove stale model-level transport overrides; the provider owns transport.
        for key in ('api', 'baseUrl', 'headers', 'cost'):
            row.pop(key, None)
        compat = row.get('compat')
        if isinstance(compat, dict):
            compat.pop('requiresOpenAiAnthropicToolPayload', None)
        cfg['baseUrl'] = BASE
        cfg['api'] = API
        cfg['models'] = [row]
        headers = cfg.get('headers')
        if isinstance(headers, dict):
            for key in list(headers):
                if key.lower().startswith('anthropic-') or key.lower() == 'x-api-key':
                    del headers[key]
            if not headers:
                cfg.pop('headers')
        summaries.append((provider, old_id, ctx, out))
    d = replace_refs(d, mapping)  # updates allowlist keys as well as values
    catalog = d['agents']['defaults'].get('models', {})
    if isinstance(catalog, dict):
        for new_ref in mapping.values():
            entry = catalog.get(new_ref)
            if isinstance(entry, dict) and isinstance(entry.get('params'), dict):
                for key in ('cacheRetention', 'cacheControlTtl', 'context1m'):
                    entry['params'].pop(key, None)
    # Do not silently inherit a per-agent model override outside this migrated chain.
    for agent in d.get('agents', {}).get('list', []):
        if agent.get('id') != 'main' or not agent.get('model'):
            continue
        m = agent['model']
        refs = [m] if isinstance(m, str) else [m.get('primary'), *m.get('fallbacks', [])]
        if any(r and r.split('/', 1)[-1] != target for r in refs):
            fail('main agent 有独立的未迁移模型覆盖；请先核对 agents.list[].model。')
    return d, summaries


def migrate_paperqa(project, target):
    """Change only the verified runtime fields and two model default literals."""
    cfg_path = project / 'configs/literature_qa.paperqa.json'
    module = project / 'orca_openclaw/literature'
    if not cfg_path.exists():
        if module.exists():
            fail(f'PaperQA 模块存在但缺配置：{cfg_path}')
        return {}  # knowledge-retrieval ablation: do not add it back
    d = load_json(cfg_path)
    if not isinstance(d.get('llm'), dict):
        fail(f'PaperQA 配置必须有 llm 对象：{cfg_path}')
    old = copy.deepcopy(d['llm'])
    d['llm']['model'] = LITELLM_PREFIX + '/' + target
    d['llm']['api_base'] = BASE
    # Keep api_key_env, temperature, timeouts, embeddings and retrieval parameters.
    if not d['llm'].get('api_key_env'):
        fail('PaperQA llm.api_key_env 缺失；不猜测凭据来源。')
    # This project's schema stores provider settings only under `llm`.
    # Remove root-level duplicates left by the earlier mistaken edit.
    d.pop('model', None)
    d.pop('api_base', None)
    plan = {cfg_path: json_bytes(d)}
    loader = module / 'paperqa_config.py'
    if loader.exists():
        text = loader.read_text(encoding='utf-8')
        pattern = r'''(model\s*=\s*str\(llm_cfg\.get\(["']model["']\)\s+or\s+)(["'])([^"']+)(\2)'''
        text, n = re.subn(pattern, lambda m: m[1] + repr(LITELLM_PREFIX + '/' + target), text)
        if n != 1:
            fail(f'PaperQA loader 结构已变，未自动修改：{loader}')
        ast.parse(text)
        plan[loader] = text.encode('utf-8')
    builder = module / 'paperqa_pipeline/index_builder_batched_move.py'
    if builder.exists():
        text = builder.read_text(encoding='utf-8')
        for flag, value in [('--litellm-model', LITELLM_PREFIX + '/' + target), ('--api-base', BASE)]:
            pattern = r'''(add_argument\(\s*["']''' + re.escape(flag) + r'''["']\s*,\s*default\s*=\s*)(["'])([^"']*)(\2)'''
            text, n = re.subn(pattern, lambda m: m[1] + repr(value), text)
            if n != 1:
                fail(f'index builder {flag} 默认值结构已变，未自动修改：{builder}')
        ast.parse(text)
        plan[builder] = text.encode('utf-8')
    return plan


def oc_dir(args):
    return Path(args.openclaw_dir).expanduser().resolve()


def selected_profile(args):
    name = ALIASES.get(args.profile, args.profile)
    if name not in set(ALIASES.values()):
        fail('此脚本只覆盖 260905 三个分支；v467 另有旧版 KG/MRAgent LLM，不能当作相同配置。')
    return oc_dir(args) / 'profiles' / (name + '.json')


def validate_model_id(target):
    if not isinstance(target, str) or not target.strip():
        fail("未设置模型 ID。先执行 export TARGET_MODEL='CloseAI /v1/models 返回的精确 ID'。")
    if target != target.strip() or any(ord(ch) < 32 or ord(ch) == 127 for ch in target):
        fail('模型 ID 不能包含首尾空格或控制字符。')
    # Deliberately no vendor/date/family allowlist: use the exact ID returned by CloseAI.
    return target


def make_plan(args):
    validate_model_id(args.model)
    p = selected_profile(args)
    source = load_json(p)
    try:
        root = Path(source['mcp']['servers']['orca']['cwd']).expanduser().resolve()
    except (KeyError, TypeError):
        fail('无法从选定 profile 的 mcp.servers.orca.cwd 确定项目；不猜路径。')
    live_path = oc_dir(args) / 'openclaw.json'
    if args.activate and live_path.exists():
        live = load_json(live_path)
        live_root = live.get('mcp', {}).get('servers', {}).get('orca', {}).get('cwd')
        if isinstance(live_root, str) and Path(live_root).expanduser().resolve() == root:
            # Preserve current same-project fixes (proxy, hooks, credentials, etc.).
            # Persist that active configuration to its matching profile as well.
            source = live
            print('SOURCE = 当前同项目 live 配置；同步保存到选定 profile。')
        else:
            print('SOURCE = 选定 profile；--activate 将明确切换实验版本。')
    changed, rows = migrate_config(source, args.model, args.context_window, args.max_tokens)
    if not root.is_dir() or not (root / 'orca_openclaw').is_dir():
        fail(f'项目目录不完整：{root}')
    plan = {p: json_bytes(changed)}
    plan.update(migrate_paperqa(root, args.model))
    if args.activate:
        # Explicit activation intentionally mirrors orca-switch's profile-to-live copy.
        plan[oc_dir(args) / 'openclaw.json'] = json_bytes(changed)
        agent_dir = Path(args.agent_dir).expanduser().resolve() if args.agent_dir else oc_dir(args) / 'agents/main/agent'
        registry = agent_dir / 'models.json'
        if registry.exists():
            reg = load_json(registry)
            if not isinstance(reg.get('providers'), dict):
                fail(f'模型注册表结构不符：{registry}')
            # Remove only the selected 20 registry entries, not the whole registry.
            # OpenClaw regenerates them from the validated source configuration.
            for provider, *_ in rows:
                reg['providers'].pop(provider, None)
            plan[registry] = json_bytes(reg)
    plan = {path: data for path, data in plan.items() if not path.exists() or path.read_bytes() != data}
    return plan, rows, root


def request_json(method, suffix, payload=None, key_env='THIRD_PARTY_API2'):
    key = os.environ.get(key_env, '').strip()
    if not key:
        fail(f'环境变量 {key_env} 未设置；先 source ~/.orca_env，不要把 API key 发给他人。')
    req = Request(BASE + suffix, method=method,
                  headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'},
                  data=json_bytes(payload) if payload is not None else None)
    try:
        with urlopen(req, timeout=180) as r:
            data = r.read(4_000_001)
            if len(data) > 4_000_000:
                fail('接口响应超出诊断大小限制。')
    except HTTPError as exc:
        text = exc.read(4000).decode('utf-8', errors='replace').replace(key, '<redacted>')
        fail(f'HTTP {exc.code}: {text}')
    except (URLError, TimeoutError) as exc:
        fail(f'接口请求失败：{str(exc).replace(key, "<redacted>")}')
    try:
        obj = json.loads(data)
    except (UnicodeDecodeError, json.JSONDecodeError):
        fail('接口没有返回 JSON。')
    if isinstance(obj, dict) and obj.get('error'):
        fail(f'接口错误：{json.dumps(obj["error"], ensure_ascii=False).replace(key, "<redacted>")}')
    return obj


def receipt_path(args):
    slug = re.sub(r'[^A-Za-z0-9._-]+', '_', args.model).strip('._-')[:72] or 'model'
    digest = hashlib.sha256(args.model.encode('utf-8')).hexdigest()[:10]
    return oc_dir(args) / 'model-migrations' / f'probe_{slug}_{digest}.json'


def probe(args):
    validate_model_id(args.model)
    check_budget(args.probe_max_tokens, 'probe-max-tokens')
    data = request_json('POST', '/chat/completions', {
        'model': args.model,
        'messages': [{'role': 'user', 'content': 'Reply with exactly SWITCH_OK.'}],
        'max_tokens': args.probe_max_tokens,
        'stream': False,
    }, args.key_env)
    try:
        choice = data['choices'][0]
        content = choice['message'].get('content')
    except (KeyError, IndexError, TypeError):
        fail('返回缺少 choices[0].message；未认定模型探针成功。')
    if not isinstance(content, str) or 'SWITCH_OK' not in content or choice.get('finish_reason') == 'length':
        fail(f'未取得完整 SWITCH_OK 回复；finish_reason={choice.get("finish_reason")!r}。可能是思考预算或服务问题，尚未改配置。')
    receipt = {'base': BASE, 'requested_model': args.model, 'returned_model': data.get('model'),
               'checked_at': datetime.now(timezone.utc).isoformat(), 'epoch': time.time(),
               'usage': data.get('usage'), 'litellm_json_test': False}
    print('请求 model =', args.model)
    print('返回 model =', data.get('model'))
    print('reply =', content)
    print('usage =', json.dumps(data.get('usage', {}), ensure_ascii=False))
    if args.litellm:
        try:
            from litellm import completion
        except ImportError:
            fail('当前 Python 没装 LiteLLM；请使用 ORCA 的同一 Python 环境，不自动安装/升级。')
        key = os.environ.get(args.key_env, '')
        try:
            r = completion(model=LITELLM_PREFIX + '/' + args.model, api_base=BASE, api_key=key,
                           messages=[{'role': 'user', 'content': 'Return only a JSON object: {"ok":true}.'}],
                           response_format={'type': 'json_object'}, max_tokens=args.probe_max_tokens,
                           timeout=180, num_retries=0)
            text = r.choices[0].message.content
            if json.loads(text).get('ok') is not True:
                fail('LiteLLM 返回的 JSON 未包含 ok=true。')
        except Exception as exc:
            fail(f'LiteLLM JSON 探针失败：{str(exc).replace(key, "<redacted>")}')
        print('LiteLLM JSON test = PASS')
        receipt['litellm_json_test'] = True
    p = receipt_path(args)
    p.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    atomic_write(p, json_bytes(receipt), 0o600)
    print('探针记录 =', p)
    print('说明：成功证明该 key 可调用此请求 ID；不独立证明供应商内部权重版本或全部 token 额度。')


def display_plan(args, plan, rows, root):
    print('PROFILE =', selected_profile(args))
    print('PROJECT =', root)
    print('TARGET  =', args.model)
    print('API     =', API, BASE)
    print('CHAIN   = 1 primary + 19 fallback = 20；provider 名称/顺序不变')
    for i, (provider, old, ctx, out) in enumerate(rows, 1):
        print(f'{i:02d}. {provider}: {old} -> {args.model}; context={ctx}, maxTokens={out}')
    print('待修改文件：')
    for path in plan:
        print(' ', path)
    print('不会修改：其他 profile、tools/skills、sessions、auth-profiles、代理环境、embedding、KG、ORCA。')
    print('API 上下文/输出预算沿用原值，除非提供了显式参数；CloseAI 实际限制须单独核对。')
    print('旧模型 cost 元数据已移除，不冒用旧报价；费用以 CloseAI 账单为准。')


def validate_live(args):
    cli = shutil.which('openclaw')
    if not cli:
        fail('找不到 openclaw 命令；不会跳过配置验证。')
    env = os.environ.copy()
    env['OPENCLAW_CONFIG_PATH'] = str(oc_dir(args) / 'openclaw.json')
    env['OPENCLAW_STATE_DIR'] = str(oc_dir(args))
    result = subprocess.run([cli, 'config', 'validate'], env=env, capture_output=True, text=True, timeout=90)
    if result.returncode:
        # Avoid printing a full config or potentially resolved credentials.
        fail('openclaw config validate 未通过；已请求回滚。请单独运行验证查看本地错误，不要贴 API key。')
    print('openclaw config validate = PASS')


def apply(args):
    if not args.activate:
        fail('apply 要求 --activate：先停 Gateway，再明确启用选定 profile。plan 可不加此选项。')
    plan, rows, root = make_plan(args)
    rec = load_json(receipt_path(args))
    if rec.get('requested_model') != args.model or rec.get('base') != BASE or time.time() - rec.get('epoch', 0) > 86400:
        fail('请在 24 小时内先用同一目标 model 运行 probe；尚未改配置。')
    if (root / 'configs/literature_qa.paperqa.json').exists() and not rec.get('litellm_json_test'):
        fail('项目有 PaperQA；先运行 probe --litellm，验证其协议与 JSON mode。')
    display_plan(args, plan, rows, root)
    if not plan:
        print('NO CHANGE')
        return
    live_path = oc_dir(args) / 'openclaw.json'
    old = load_json(live_path) if live_path.exists() else {}
    m = old.get('agents', {}).get('defaults', {}).get('model', {})
    old_name = m.get('primary', 'unknown') if isinstance(m, dict) else str(m)
    old_name = re.sub(r'[^A-Za-z0-9._-]', '_', old_name.split('/')[-1])
    stamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    backup = oc_dir(args) / 'model-switch-backups' / (old_name + '+' + stamp)
    backup.mkdir(parents=True, mode=0o700)
    os.chmod(backup.parent, 0o700)
    manifest = {'target': args.model, 'profile': str(selected_profile(args)), 'files': []}
    for i, (path, data) in enumerate(plan.items()):
        if path.is_symlink():
            fail(f'拒绝符号链接：{path}')
        exists = path.exists()
        before = path.read_bytes() if exists else b''
        mode = stat.S_IMODE(path.stat().st_mode) if exists else 0o600
        saved = backup / f'{i:02d}_{path.name}'
        atomic_write(saved, before, 0o600)
        manifest['files'].append({'path': str(path), 'backup': saved.name, 'existed': exists,
                                  'mode': mode, 'before': sha(before), 'after': sha(data)})
    atomic_write(backup / 'manifest.json', json_bytes(manifest), 0o600)
    written = []
    try:
        for entry in manifest['files']:
            path = Path(entry['path'])
            current = path.read_bytes() if path.exists() else b''
            if sha(current) != entry['before']:
                fail(f'检测到并发配置更改：{path}')
            atomic_write(path, plan[path], entry['mode'])
            written.append(entry)
        validate_live(args)
    except BaseException:
        for entry in reversed(written):
            path = Path(entry['path'])
            if entry['existed']:
                atomic_write(path, (backup / entry['backup']).read_bytes(), entry['mode'])
            else:
                path.unlink(missing_ok=True)
        print('迁移未完成，已恢复本次覆盖文件；备份：', backup, file=sys.stderr)
        raise
    print('BACKUP =', backup)
    print('APPLIED；仍需启动 Gateway、新建 Session，并用 verify 检查运行时注册表。')


def verify(args):
    p = oc_dir(args) / 'openclaw.json'
    d = load_json(p)
    chain = model_chain(d)
    reg_path = Path(args.agent_dir).expanduser() / 'models.json' if args.agent_dir else oc_dir(args) / 'agents/main/agent/models.json'
    reg = load_json(reg_path) if reg_path.exists() else {}
    errors = []
    for i, ref in enumerate(chain, 1):
        provider, model = ref.split('/', 1)
        cfg = d.get('models', {}).get('providers', {}).get(provider, {})
        runtime = reg.get('providers', {}).get(provider, {})
        source_ok = model == args.model and cfg.get('api') == API and cfg.get('baseUrl', '').rstrip('/') == BASE
        runtime_rows = [r for r in runtime.get('models', []) if r.get('id') == args.model]
        source_rows = [r for r in cfg.get('models', []) if r.get('id') == args.model]
        runtime_ok = runtime.get('api') == API and runtime.get('baseUrl', '').rstrip('/') == BASE and len(runtime_rows) == 1 and len(source_rows) == 1
        if runtime_ok:
            runtime_ok = all(runtime_rows[0].get(k) == source_rows[0].get(k) for k in ('contextWindow', 'maxTokens'))
        print(f'{i:02d}. {ref} | source={"OK" if source_ok else "FAIL"} | registry={"OK" if runtime_ok else "PENDING/DIFF"}')
        if not source_ok or not runtime_ok:
            errors.append(provider)
    root_value = d.get('mcp', {}).get('servers', {}).get('orca', {}).get('cwd')
    if root_value:
        config = Path(root_value) / 'configs/literature_qa.paperqa.json'
        if config.exists():
            llm = load_json(config).get('llm', {})
            print('PaperQA model =', llm.get('model'))
            print('PaperQA api_base =', llm.get('api_base'))
            if llm.get('model') != LITELLM_PREFIX + '/' + args.model or llm.get('api_base') != BASE:
                errors.append('PaperQA')
        else:
            print('PaperQA 配置不存在（检索消融版正常）；未新增模块。')
    if errors:
        fail('不一致/尚未生成：' + ', '.join(errors) + '。先启动/重新加载，再核对；不要当作运行态验收成功。')
    print('PASS：主配置与落盘 registry 的 20 路一致；还需用新 session 的实际请求记录确认。')


def rollback(args):
    if not args.backup:
        fail('rollback 要求 --backup <打印的备份目录>')
    root = Path(args.backup).expanduser().resolve()
    m = load_json(root / 'manifest.json')
    for entry in m['files']:
        path = Path(entry['path'])
        current = path.read_bytes() if path.exists() else b''
        if sha(current) not in (entry['before'], entry['after']):
            # models.json is legitimately regenerated by OpenClaw after startup.
            if path.name != 'models.json':
                fail(f'该文件迁移后又有修改，拒绝覆盖：{path}')
        if sha((root / entry['backup']).read_bytes()) != entry['before']:
            fail('备份文件校验失败。')
    for entry in reversed(m['files']):
        path = Path(entry['path'])
        if entry['existed']:
            atomic_write(path, (root / entry['backup']).read_bytes(), entry['mode'])
        else:
            path.unlink(missing_ok=True)
    print('RESTORED；请验证配置并重启 Gateway，新开 Session。')


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['list', 'probe', 'plan', 'apply', 'verify', 'rollback'])
    parser.add_argument('--model', default=os.environ.get('TARGET_MODEL', '').strip(), help='任意精确模型 ID；默认读取 TARGET_MODEL 环境变量')
    parser.add_argument('--filter', default='', help='list 子命令的可选 ID 子串过滤条件')
    parser.add_argument('--probe-max-tokens', type=int, default=int(os.environ.get('TARGET_PROBE_MAX_TOKENS', '4096')), help='探针最大输出 token 数；也可用 TARGET_PROBE_MAX_TOKENS')
    parser.add_argument('--profile', default='260905', help='260905 / 260905-no-retrieval / 260905-no-result-analysis')
    parser.add_argument('--openclaw-dir', default=str(Path.home() / '.openclaw'))
    parser.add_argument('--agent-dir', help='只在主 agent 使用自定义目录时指定')
    parser.add_argument('--key-env', default=DEFAULT_KEY_ENV)
    parser.add_argument('--context-window', type=int, default=int(os.environ['TARGET_CONTEXT_WINDOW']) if os.environ.get('TARGET_CONTEXT_WINDOW', '').strip() else None, help='不填则保留该 profile 的现有预算；也可用 TARGET_CONTEXT_WINDOW')
    parser.add_argument('--max-tokens', type=int, default=int(os.environ['TARGET_MAX_TOKENS']) if os.environ.get('TARGET_MAX_TOKENS', '').strip() else None, help='不填则保留该 profile 的现有输出预算；也可用 TARGET_MAX_TOKENS')
    parser.add_argument('--litellm', action='store_true', help='额外进行一次 LiteLLM JSON mode 请求（PaperQA 使用 OpenAI-compatible 入口时）')
    parser.add_argument('--activate', action='store_true', help='明确启用选定 profile 并失效对应20路旧registry')
    parser.add_argument('--backup')
    args = parser.parse_args()
    try:
        if args.command == 'list':
            d = request_json('GET', '/models', key_env=args.key_env)
            models = d.get('data', [])
            ids = sorted({r.get('id', '') for r in models if isinstance(r, dict) and isinstance(r.get('id'), str) and r.get('id')})
            needle = getattr(args, 'filter', '') or ''
            if needle:
                ids = [item for item in ids if needle.casefold() in item.casefold()]
            print('\n'.join(ids) if ids else '模型列表为空或没有匹配项；请检查 API key 权限和 CloseAI 控制台，未改配置。')
        elif args.command == 'probe':
            validate_model_id(args.model)
            probe(args)
        elif args.command == 'plan':
            validate_model_id(args.model)
            plan, rows, root = make_plan(args)
            display_plan(args, plan, rows, root)
        elif args.command == 'apply':
            validate_model_id(args.model)
            apply(args)
        elif args.command == 'verify':
            validate_model_id(args.model)
            verify(args)
        else:
            rollback(args)
    except (RuntimeError, OSError, ValueError, subprocess.SubprocessError) as exc:
        print('ERROR:', str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
