from __future__ import annotations
import re
from dataclasses import dataclass
from pathlib import Path

TASK_RE=re.compile(r"^###\s+(SQT\d{2})\s+[—-]\s+(.+?)\s*$")
ROW_RE=re.compile(r"^\|\s*(SQT\d{2}_\d{2})\s*\|\s*Core\s*\|(.+)$")
@dataclass(frozen=True)
class RubricItem:
    item_id:str; dimension:str; critical:bool; question:str; evidence_hint:str
@dataclass(frozen=True)
class TaskRubric:
    task_id:str; source_id:str; title:str; focus:str; items:tuple[RubricItem,...]

def parse_questionnaire(path:Path)->dict[str,TaskRubric]:
    lines=path.read_text(encoding='utf-8-sig').splitlines(); tasks={}; current=None
    for line in lines:
        m=TASK_RE.match(line)
        if m:
            current=m.group(1); tasks[current]={'source_id':current,'title':m.group(2).strip(),'focus':'','items':[]}; continue
        if current and line.startswith('重点：'): tasks[current]['focus']=line.strip(); continue
        m=ROW_RE.match(line)
        if not m or current is None: continue
        cells=[c.strip() for c in ('|'+m.group(2)).strip('|').split('|')]
        if len(cells)<4: raise ValueError(f'Malformed row: {line}')
        dim,critical,q,evidence=cells[:4]
        tasks[current]['items'].append(RubricItem(m.group(1),dim,'★' in critical,q,evidence.strip('` ')))
    parsed={k:TaskRubric(k,v['source_id'],v['title'],v['focus'],tuple(v['items'])) for k,v in tasks.items()}
    if set(parsed)!={f'SQT{i:02d}' for i in range(1,8)}: raise ValueError(f'Expected SQT01..SQT07, got {sorted(parsed)}')
    bad={k:len(v.items) for k,v in parsed.items() if len(v.items)!=10}
    if bad: raise ValueError(f'Every task must have ten Core items: {bad}')
    return parsed

def parse_prompts(path:Path)->dict[str,str]:
    text=path.read_text(encoding='utf-8-sig')
    matches=list(re.finditer(r'(?m)^##\s+(SQT\d{2})\s+-.*$',text)); out={}
    for i,m in enumerate(matches):
        end=matches[i+1].start() if i+1<len(matches) else len(text)
        block=text[m.end():end]; fence=re.search(r'```text\s*(.*?)\s*```',block,re.S)
        out[m.group(1)]=fence.group(1).strip() if fence else block.strip()
    return out
