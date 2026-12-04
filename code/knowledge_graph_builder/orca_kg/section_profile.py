from __future__ import annotations

import math
import re
from statistics import median
from typing import Any

from orca_kg.utils import compact_text, extract_inline_code, extract_placeholders, normalize_name

_CODE_FENCE_RE = re.compile(r'^(```|~~~)')
_MD_TABLE_RE = re.compile(r'^\s*\|.*\|\s*$')
_MD_ALIGN_RE = re.compile(r'^\s*\|?(?:\s*:?-{3,}:?\s*\|)+\s*:?-{3,}:?\s*\|?\s*$')
_PSEUDO_TABLE_RE = re.compile(r'\S+(?:\s{2,}\S+){2,}')
_HEADING_RE = re.compile(r'^\s{0,3}#{1,6}\s+')
_BULLET_RE = re.compile(r'^\s*(?:[-*+]\s+|\d+[.)]\s+)')
_NOTE_RE = re.compile(r'^\s*(?:note|warning|caution|important|tip)\s*[:：-]', re.IGNORECASE)
_OPTION_RE = re.compile(r'(?<!\w)(?:--?[A-Za-z][\w-]*|%[A-Za-z][\w-]*|\*[A-Za-z][\w-]*)(?!\w)')
_FILE_RE = re.compile(r'\b[\w./-]+\.(?:inp|out|gbw|xyz|tmp|txt|dat|log|cfg|json|yaml|yml|exe|run)\b', re.IGNORECASE)
_ENV_RE = re.compile(r'\b[A-Z][A-Z0-9_]{2,}\b')
_CODE_WORD_RE = re.compile(r'`[^`]+`|\b(?:orca(?:_plot)?|mpirun|%\w+|!\w+|\*xyz|\*\s*xyz)\b', re.IGNORECASE)

CONTENT_CUES = ('error', 'warning', 'problem', 'fail', 'failure', 'cannot', 'unable', 'recommend', 'recommended', 'should', 'must', 'best', 'solution', 'workaround', 'restart', 'useful for', 'suitable for', 'if you want', 'when ')
SYNTAX_CUES = ('%', '!', '*xyz', '* xyz', 'keyword', 'keywords', 'option', 'options', 'parameter', 'parameters', 'block', 'blocks', 'input file', 'syntax', 'flag', 'flags')
TEMPLATE_CUES = ('example', 'examples', 'template', 'templates', 'placeholder', 'placeholders', 'usage', 'recipe', 'snippet')
WORKFLOW_CUES = ('first', 'then', 'next', 'finally', 'run ', 'set ', 'create ', 'check ', 'add ', 'copy ', 'restart ')


def _clean_line(line: str) -> str:
    return re.sub(r'\s+', ' ', (line or '').strip())


def _table_rows(block_text: str) -> list[list[str]]:
    rows = []
    for raw in (block_text or '').splitlines():
        line = raw.strip()
        if not line or _MD_ALIGN_RE.match(line):
            continue
        if '|' in line:
            parts = [normalize_name(cell.strip()) for cell in line.strip('|').split('|')]
        else:
            parts = [normalize_name(cell.strip()) for cell in re.split(r'\s{2,}', line) if cell.strip()]
        if any(parts):
            rows.append([p for p in parts if p])
    return rows


def _table_summary(rows: list[list[str]], max_rows: int = 5, max_cols: int = 6) -> str:
    if not rows:
        return ''
    header = rows[0][:max_cols]
    body = rows[1:1 + max_rows]
    head_txt = ' | '.join(header)
    snippets = []
    for row in body:
        row_txt = ' | '.join(row[:max_cols])
        if row_txt:
            snippets.append(row_txt)
    suffix = ' ; '.join(snippets) if snippets else ''
    return f"TABLE[{head_txt}] :: {suffix}" if suffix else f"TABLE[{head_txt}]"


def _classify_table(rows: list[list[str]]) -> str:
    header = ' '.join(rows[0]).lower() if rows else ''
    if any(tok in header for tok in ('keyword', 'option', 'parameter', 'default', 'block', 'command', 'example', 'usage')):
        return 'schema'
    return 'descriptive'


def parse_blocks(text: str) -> list[dict[str, Any]]:
    text = text or ''
    lines = text.splitlines()
    blocks: list[dict[str, Any]] = []
    i = 0
    while i < len(lines):
        stripped = lines[i].rstrip('\n')
        if not stripped.strip():
            i += 1
            continue
        if _CODE_FENCE_RE.match(stripped.strip()):
            fence = stripped.strip()[:3]
            chunk = [stripped]
            i += 1
            while i < len(lines):
                nxt = lines[i].rstrip('\n')
                chunk.append(nxt)
                if lines[i].strip().startswith(fence):
                    i += 1
                    break
                i += 1
            blocks.append({'type': 'code_block', 'text': '\n'.join(chunk)})
            continue
        if _HEADING_RE.match(stripped):
            blocks.append({'type': 'heading', 'text': _clean_line(stripped)})
            i += 1
            continue
        if _NOTE_RE.match(stripped):
            chunk = [stripped]
            i += 1
            while i < len(lines):
                nxt = lines[i].rstrip('\n')
                if not nxt.strip() or _HEADING_RE.match(nxt) or _MD_TABLE_RE.match(nxt) or _BULLET_RE.match(nxt):
                    break
                chunk.append(nxt)
                i += 1
            blocks.append({'type': 'note_warning_block', 'text': '\n'.join(chunk)})
            continue
        if _MD_TABLE_RE.match(stripped) or (_PSEUDO_TABLE_RE.search(stripped) and stripped.count('  ') >= 2 and len(stripped.split()) >= 3):
            table_lines = [stripped]
            i += 1
            while i < len(lines):
                nxt = lines[i].rstrip('\n')
                if not nxt.strip():
                    break
                if _MD_TABLE_RE.match(nxt) or _MD_ALIGN_RE.match(nxt) or (_PSEUDO_TABLE_RE.search(nxt) and nxt.count('  ') >= 2):
                    table_lines.append(nxt)
                    i += 1
                    continue
                break
            block_type = 'markdown_table' if any('|' in ln for ln in table_lines) else 'pseudo_table'
            blocks.append({'type': block_type, 'text': '\n'.join(table_lines)})
            continue
        if _BULLET_RE.match(stripped):
            chunk = [stripped]
            i += 1
            while i < len(lines):
                nxt = lines[i].rstrip('\n')
                if not nxt.strip() or not _BULLET_RE.match(nxt):
                    break
                chunk.append(nxt)
                i += 1
            blocks.append({'type': 'ordered_list' if re.match(r'^\s*\d+', stripped) else 'bullet_list', 'text': '\n'.join(chunk)})
            continue
        chunk = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i].rstrip('\n')
            if not nxt.strip() or _HEADING_RE.match(nxt) or _BULLET_RE.match(nxt) or _MD_TABLE_RE.match(nxt) or _NOTE_RE.match(nxt) or _CODE_FENCE_RE.match(nxt.strip()):
                break
            chunk.append(nxt)
            i += 1
        blocks.append({'type': 'paragraph', 'text': '\n'.join(chunk)})

    enriched: list[dict[str, Any]] = []
    for idx, block in enumerate(blocks, start=1):
        btype = block['type']
        btext = block['text']
        raw_len = len(btext)
        semantic_len = len(_clean_line(btext))
        meta: dict[str, Any] = {'index': idx, 'type': btype, 'text': btext, 'raw_len': raw_len, 'semantic_len': semantic_len, 'compact_text': compact_text(_clean_line(btext), 280)}
        if btype in {'markdown_table', 'pseudo_table'}:
            rows = _table_rows(btext)
            header = rows[0] if rows else []
            pad_chars = max(0, raw_len - sum(len(''.join(r)) for r in rows))
            semantic_chars = sum(len(' '.join(r)) for r in rows)
            meta.update({
                'rows': rows,
                'row_count': len(rows),
                'col_count_max': max((len(r) for r in rows), default=0),
                'header': header,
                'table_kind': _classify_table(rows),
                'padding_ratio': (pad_chars / max(raw_len, 1)),
                'semantic_len': semantic_chars,
                'compact_text': _table_summary(rows),
            })
        enriched.append(meta)
    return enriched


def build_section_profile(text: str, metadata: dict[str, Any] | None = None) -> dict[str, Any]:
    metadata = metadata or {}
    blocks = parse_blocks(text)
    block_counts: dict[str, int] = {}
    raw_len = len(text or '')
    para_len = sum(b['semantic_len'] for b in blocks if b['type'] in {'paragraph', 'heading', 'note_warning_block'})
    list_len = sum(b['semantic_len'] for b in blocks if b['type'] in {'bullet_list', 'ordered_list'})
    code_len = sum(b['semantic_len'] for b in blocks if b['type'] == 'code_block')
    table_semantic_len = sum(b['semantic_len'] for b in blocks if b['type'] in {'markdown_table', 'pseudo_table'})
    for b in blocks:
        block_counts[b['type']] = block_counts.get(b['type'], 0) + 1
    effective_len = int(para_len + list_len + 0.5 * code_len + 0.3 * table_semantic_len)
    lower = (text or '').lower()
    cue_counts = {
        'content': sum(lower.count(c) for c in CONTENT_CUES),
        'syntax': sum(lower.count(c) for c in SYNTAX_CUES),
        'template': sum(lower.count(c) for c in TEMPLATE_CUES),
        'workflow': sum(lower.count(c) for c in WORKFLOW_CUES),
    }
    explicit_counts = {
        'inline_code': len(extract_inline_code(text)),
        'placeholders': len(extract_placeholders(text)),
        'option_like': len(_OPTION_RE.findall(text or '')),
        'file_like': len(_FILE_RE.findall(text or '')),
        'env_like': len(_ENV_RE.findall(text or '')),
        'code_word_like': len(_CODE_WORD_RE.findall(text or '')),
    }
    tokens = re.findall(r'\b[A-Za-z][A-Za-z0-9_./%-]{2,}\b', text or '')
    unique_terms = len(set(tokens))
    repetition_ratio = 1.0 - (unique_terms / max(len(tokens), 1))
    table_blocks = [b for b in blocks if b['type'] in {'markdown_table', 'pseudo_table'}]
    table_padding_ratio = sum(float(b.get('padding_ratio', 0.0)) for b in table_blocks) / len(table_blocks) if table_blocks else 0.0
    profile = {
        'raw_len': raw_len,
        'effective_len': max(0, effective_len),
        'block_counts': block_counts,
        'block_type_count': sum(1 for v in block_counts.values() if v > 0),
        'cue_counts': cue_counts,
        'explicit_counts': explicit_counts,
        'unique_term_count': unique_terms,
        'repetition_ratio': repetition_ratio,
        'table_padding_ratio': table_padding_ratio,
        'blocks': blocks,
        'block_summary': [{'index': b['index'], 'type': b['type'], 'compact_text': b['compact_text'], 'semantic_len': b['semantic_len']} for b in blocks[:24]],
        'metadata_hints': {
            'title': str(metadata.get('title') or ''),
            'header_1': str(metadata.get('header_1') or ''),
            'header_2': str(metadata.get('header_2') or ''),
            'header_3': str(metadata.get('header_3') or ''),
        },
    }
    return profile


def _percentile_rank(values: list[float], value: float) -> float:
    if not values:
        return 0.5
    le = sum(1 for x in values if x <= value)
    return le / len(values)


def build_corpus_profile(profiles: list[dict[str, Any]], llm_max_chars: int) -> dict[str, Any]:
    eff_values = [float(p.get('effective_len', 0)) for p in profiles] or [1.0]
    content_scores = [float(p['cue_counts'].get('content', 0) + p['cue_counts'].get('workflow', 0) + p['block_counts'].get('paragraph', 0)) for p in profiles]
    syntax_scores = [float(p['cue_counts'].get('syntax', 0) + p['explicit_counts'].get('option_like', 0) + p['block_counts'].get('code_block', 0)) for p in profiles]
    template_scores = [float(p['cue_counts'].get('template', 0) + p['explicit_counts'].get('placeholders', 0) + p['block_counts'].get('markdown_table', 0)) for p in profiles]
    corpus = {
        'effective_len_median': median(eff_values),
        'content_score_median': median(content_scores) if content_scores else 0.0,
        'syntax_score_median': median(syntax_scores) if syntax_scores else 0.0,
        'template_score_median': median(template_scores) if template_scores else 0.0,
        'section_count': len(profiles),
    }
    base_target = max(2600, min(int(llm_max_chars * 0.85), llm_max_chars - 500))
    for p, c_score, s_score, t_score in zip(profiles, content_scores, syntax_scores, template_scores):
        c_rank = _percentile_rank(content_scores, c_score)
        s_rank = _percentile_rank(syntax_scores, s_score)
        t_rank = _percentile_rank(template_scores, t_score)
        prose_weight = p['block_counts'].get('paragraph', 0) + p['block_counts'].get('note_warning_block', 0)
        struct_weight = p['block_counts'].get('code_block', 0) + p['block_counts'].get('markdown_table', 0) + p['block_counts'].get('pseudo_table', 0)
        table_heavy = (p['block_counts'].get('markdown_table', 0) + p['block_counts'].get('pseudo_table', 0) >= 2) and p.get('table_padding_ratio', 0.0) >= 0.18
        prose_heavy = prose_weight >= max(2, struct_weight)
        target = base_target
        if table_heavy or s_rank >= 0.75:
            target = int(base_target * 0.75)
        elif prose_heavy and c_rank >= 0.60:
            target = int(base_target * 0.95)
        overlap = 700
        if c_rank >= 0.75:
            overlap = 900
        elif table_heavy or s_rank >= 0.75:
            overlap = 450
        p['adaptive'] = {
            'content_rank': round(c_rank, 4),
            'syntax_rank': round(s_rank, 4),
            'template_rank': round(t_rank, 4),
            'prose_heavy': prose_heavy,
            'table_heavy': table_heavy,
            'content_priority': 'high' if c_rank >= 0.75 else ('medium' if c_rank >= 0.40 else 'low'),
            'syntax_priority': 'high' if s_rank >= 0.75 else ('medium' if s_rank >= 0.40 else 'low'),
            'template_priority': 'high' if t_rank >= 0.75 else ('medium' if t_rank >= 0.40 else 'low'),
            'segment_target_chars': max(2400, target),
            'segment_overlap_chars': overlap,
            'semantic_yield': round((c_score + s_score + t_score + p.get('unique_term_count', 0) / 20.0) / max(math.sqrt(max(p.get('raw_len', 1), 1)), 1.0), 4),
        }
    return corpus


def profile_summary_for_prompt(profile: dict[str, Any]) -> dict[str, Any]:
    adaptive = profile.get('adaptive') or {}
    return {
        'raw_len': profile.get('raw_len', 0),
        'effective_len': profile.get('effective_len', 0),
        'block_counts': profile.get('block_counts', {}),
        'cue_counts': profile.get('cue_counts', {}),
        'explicit_counts': profile.get('explicit_counts', {}),
        'content_priority': adaptive.get('content_priority', 'medium'),
        'syntax_priority': adaptive.get('syntax_priority', 'medium'),
        'template_priority': adaptive.get('template_priority', 'medium'),
        'table_heavy': adaptive.get('table_heavy', False),
        'prose_heavy': adaptive.get('prose_heavy', False),
        'block_summary': profile.get('block_summary', [])[:12],
    }


def compact_block_text_for_llm(block: dict[str, Any]) -> str:
    btype = block.get('type')
    if btype in {'markdown_table', 'pseudo_table'}:
        rows = block.get('rows') or _table_rows(block.get('text', ''))
        if not rows:
            return block.get('compact_text') or ''
        kind = block.get('table_kind') or _classify_table(rows)
        selected = rows[:8] if kind == 'schema' else rows[:5]
        return _table_summary(selected)
    return block.get('text') or ''
