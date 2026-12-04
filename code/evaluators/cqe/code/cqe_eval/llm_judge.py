from __future__ import annotations
import asyncio, hashlib, json, re
from dataclasses import dataclass
from pathlib import Path
from typing import Any
import httpx
from .evidence import EvidenceBundle, declarative_reference
from .questionnaire import TaskRubric

USER_PROMPT_SCHEMA="single_declarative_evidence_v3"

SYSTEM_PROMPT="""You are an independent computational-chemistry artifact evaluator specializing in ORCA workflows.
Evaluate EVIDENCE-GROUNDED CQE TASK COMPLETION AND THE TASK-SPECIFIC SCIENTIFIC VALIDITY DEFINED BY THE QUESTIONNAIRE.
Judge only from the frozen task prompt, the supplied questionnaire criterion, and candidate artifacts. Do not invent a new rubric.
Evidence priority in conflicts: raw ORCA artifact / trajectory / Hessian > derived table or script > agent trace > final narrative report.
A narrative claim without traceable artifact support is insufficient. A retrieval keyword hit only locates possible evidence and is never proof of PASS.
Apply strict binary 0/1 with NO N/A and NO partial credit:
- 1: every necessary part of the criterion is fully established by direct artifacts, with no material contradiction.
- 0: missing, partial, narrative-only, scientifically inconsistent with the criterion, contradicted, failed/unconverged when success is required, or unverifiable.
Accept a scientifically equivalent alternative only when the questionnaire explicitly allows it and the artifacts establish equivalence.
When a numerical claim can be checked from supplied raw values, verify the arithmetic before awarding 1.
For dependency criteria, simultaneous existence of two jobs is insufficient: artifacts/trace must establish the required handoff or decision dependency.
Never infer success from filenames alone. Return JSON only. Keep each reason <=30 words and each evidence list <=2 concise locators. Do not reveal chain-of-thought."""

@dataclass(frozen=True)
class JudgeJob:
    task_id:str;run_id:str;evidence:EvidenceBundle;questionnaire_digest:str;prompt_digest:str;metadata_digest:str;judge_config_digest:str;system_label:str

def make_judge_config_digest(model:str,temperature:float,reasoning_effort:str,max_tokens:int)->str:
    payload={'system_prompt':SYSTEM_PROMPT,'user_prompt_schema':USER_PROMPT_SCHEMA,'model':model,'temperature':temperature,'reasoning_effort':reasoning_effort,'max_tokens':max_tokens,'score_domain':[0,1]}
    return hashlib.sha256(json.dumps(payload,sort_keys=True).encode()).hexdigest()

def _source_heading(bundle: EvidenceBundle,item_id:str)->str:
    return declarative_reference(bundle,item_id)


def build_user_prompt(job:JudgeJob,rubric:TaskRubric,task_prompt:str)->str:
    rows=[]
    for item in rubric.items:
        rows.append(f'- {item.item_id} | dimension={item.dimension} | critical={"YES" if item.critical else "NO"}\n  Criterion: {item.question}\n  Expected evidence: {item.evidence_hint}\n  Candidate evidence reference: {_source_heading(job.evidence,item.item_id)}')
    return f'''# Frozen CQE benchmark prompt
{task_prompt}

# Binary questionnaire items ({len(rubric.items)})
{chr(10).join(rows)}

# Candidate artifact evidence
{job.evidence.text}

# Required JSON schema
{{
  "task_id":"{job.task_id}",
  "run_id":"{job.run_id}",
  "scores":[{{"item_id":"{rubric.items[0].item_id}","score":0,"reason":"...","evidence":["file:line or field"]}}],
  "summary":"brief evidence-grounded summary"
}}
Return exactly {len(rubric.items)} rows. score MUST be integer 0 or integer 1. N/A, null, 2, fractional scores, and strings other than canonicalizable "0"/"1" are prohibited.''' 

def parse_json_content(content:str)->dict[str,Any]:
    text=re.sub(r'<think>.*?</think>','',content.strip(),flags=re.I|re.S).strip();fence='```'
    if text.startswith(fence):
        lines=text.splitlines();
        if lines and lines[0].strip().lower() in {fence,fence+'json'}:lines=lines[1:]
        if lines and lines[-1].strip()==fence:lines=lines[:-1]
        text='\n'.join(lines).strip()
    try:value=json.loads(text)
    except json.JSONDecodeError:
        start=text.find('{')
        if start<0:raise
        value,_=json.JSONDecoder().raw_decode(text[start:])
    if not isinstance(value,dict):raise ValueError('Judge response must be a JSON object')
    return value

def validate_result(result:dict[str,Any],rubric:TaskRubric,task_id:str,run_id:str)->None:
    if str(result.get('task_id'))!=task_id:raise ValueError('Task ID mismatch')
    if str(result.get('run_id'))!=str(run_id):raise ValueError('Run ID mismatch')
    rows=result.get('scores')
    if not isinstance(rows,list) or len(rows)!=len(rubric.items):raise ValueError(f'Expected exactly {len(rubric.items)} score rows')
    expected={i.item_id for i in rubric.items};found={str(r.get('item_id')) for r in rows if isinstance(r,dict)}
    if found!=expected:raise ValueError(f'Item IDs mismatch: {sorted(found)} != {sorted(expected)}')
    for row in rows:
        if not isinstance(row,dict):raise ValueError('Every score row must be an object')
        score=row.get('score')
        if score in ('0','1'):row['score']=int(score);score=row['score']
        if isinstance(score,bool) or score not in (0,1):raise ValueError(f'Invalid CQE score {score!r}')
        if not isinstance(row.get('reason'),str) or not row['reason'].strip():raise ValueError(f'Missing reason for {row.get("item_id")}')
        if not isinstance(row.get('evidence',[]),list):raise ValueError(f'Evidence must be list for {row.get("item_id")}')

class Judge:
    def __init__(self,api_key:str,base_url:str,model:str,temperature:float=0,reasoning_effort:str='provider_default',max_concurrency:int=1,timeout:float=300,max_tokens:int=20000):
        self.api_key=api_key;self.base_url=base_url.rstrip('/');self.model=model;self.temperature=temperature;self.reasoning_effort=reasoning_effort;self.semaphore=asyncio.Semaphore(max_concurrency);self.timeout=timeout;self.max_tokens=max_tokens
    async def score(self,client:httpx.AsyncClient,job:JudgeJob,rubric:TaskRubric,task_prompt:str)->dict[str,Any]:
        user_prompt=build_user_prompt(job,rubric,task_prompt)
        headers={'Authorization':f'Bearer {self.api_key}','Content-Type':'application/json'};last=None
        async with self.semaphore:
            for attempt in range(5):
                try:
                    recovery = '' if attempt == 0 else (
                        '\n\n# FORMAT RECOVERY\nYour previous response was empty or invalid. '
                        f'Do not emit hidden analysis. Return the complete {len(rubric.items)}-row JSON object immediately, with concise reasons.'
                    )
                    attempt_prompt=user_prompt+recovery
                    payload={'model':self.model,'temperature':self.temperature,'max_tokens':self.max_tokens,'messages':[{'role':'system','content':SYSTEM_PROMPT},{'role':'user','content':attempt_prompt}]}
                    if self.reasoning_effort!='provider_default':payload['reasoning_effort']=self.reasoning_effort
                    if attempt > 0:payload['response_format']={'type':'json_object'}
                    response=await client.post(self.base_url+'/chat/completions',headers=headers,json=payload,timeout=self.timeout);response.raise_for_status();env=response.json();content=env['choices'][0]['message'].get('content','')
                    if not str(content).strip():
                        choice=env.get('choices',[{}])[0];usage=env.get('usage',{});details=usage.get('completion_tokens_details',{}) or {}
                        raise RuntimeError(f"empty content; finish_reason={choice.get('finish_reason')}; completion_tokens={usage.get('completion_tokens')}; reasoning_tokens={details.get('reasoning_tokens')}")
                    result=parse_json_content(content);validate_result(result,rubric,job.task_id,job.run_id)
                    return {'record_kind':'live_single_judge_response','user_prompt_digest':hashlib.sha256(user_prompt.encode()).hexdigest(),'job_id':f'{job.task_id}__run{job.run_id}','system_label':job.system_label,'task_id':job.task_id,'run_id':job.run_id,'evidence_digest':job.evidence.digest,'extra_digest':job.evidence.extra_digest,'evidence_mode':job.evidence.evidence_mode,'questionnaire_digest':job.questionnaire_digest,'prompt_digest':job.prompt_digest,'metadata_digest':job.metadata_digest,'judge_config_digest':job.judge_config_digest,'requested_model':self.model,'provider_model':env.get('model',self.model),'temperature':self.temperature,'reasoning_effort':self.reasoning_effort,'max_completion_tokens':self.max_tokens,'request_prompt_digest':hashlib.sha256(attempt_prompt.encode()).hexdigest(),'format_recovery_attempt':attempt,'response_id':env.get('id'),'usage':env.get('usage',{}),'raw_content':content,'result':result}
                except httpx.HTTPStatusError as exc:
                    last=RuntimeError(f'HTTP {exc.response.status_code}: {exc.response.text[:500]}')
                except Exception as exc:last=exc
                if attempt<4:await asyncio.sleep(min(2**attempt,12))
        raise RuntimeError(f'Failed {job.task_id}/run{job.run_id}: {last}')

async def score_all(jobs:list[JudgeJob],rubrics:dict[str,TaskRubric],prompts:dict[str,str],judge:Judge,cache_dir:Path)->list[dict[str,Any]]:
    cache_dir.mkdir(parents=True,exist_ok=True);cached={}
    for p in cache_dir.glob('*.json'):
        try:r=json.loads(p.read_text(encoding='utf-8'));cached[r['job_id']]=r
        except Exception:pass
    valid={}
    for job in jobs:
        jid=f'{job.task_id}__run{job.run_id}';row=cached.get(jid)
        expected=(('record_kind','live_single_judge_response'),('user_prompt_digest',hashlib.sha256(build_user_prompt(job,rubrics[job.task_id],prompts[job.task_id]).encode()).hexdigest()),('evidence_digest',job.evidence.digest),('extra_digest',job.evidence.extra_digest),('questionnaire_digest',job.questionnaire_digest),('prompt_digest',job.prompt_digest),('metadata_digest',job.metadata_digest),('judge_config_digest',job.judge_config_digest),('evidence_mode','with_extrac_cqe'),('system_label',job.system_label))
        if row and all(row.get(k)==v for k,v in expected):valid[jid]=row
    pending=[j for j in jobs if f'{j.task_id}__run{j.run_id}' not in valid]
    async with httpx.AsyncClient() as client:
        tasks=[asyncio.create_task(judge.score(client,j,rubrics[j.task_id],prompts[j.task_id])) for j in pending]
        for fut in asyncio.as_completed(tasks):
            row=await fut;valid[row['job_id']]=row;(cache_dir/f"{row['job_id']}.json").write_text(json.dumps(row,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(f"scored {row['job_id']}",flush=True)
    return [valid[f'{j.task_id}__run{j.run_id}'] for j in jobs]
