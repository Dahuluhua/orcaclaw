from __future__ import annotations
import argparse, asyncio, hashlib, json, os, shutil, tempfile, zipfile
from pathlib import Path
from .config import EvalConfig, FROZEN_COMMON_CHAR_LIMIT, TASK_IDS
from .discovery import discover
from .evidence import build_evidence, write_bundle
from .llm_judge import Judge, JudgeJob, make_judge_config_digest, score_all
from .questionnaire import parse_prompts, parse_questionnaire
from .reporting import write_all_reports

def sha256_file(path:Path)->str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for c in iter(lambda:f.read(1024*1024),b''):h.update(c)
    return h.hexdigest()

def load_env_file(path:Path|None)->None:
    if path is None:return
    if not path.is_file():raise FileNotFoundError(path)
    for raw in path.read_text(encoding='utf-8-sig').splitlines():
        line=raw.strip()
        if not line or line.startswith('#'):continue
        if line.lower().startswith('export '):line=line[7:].lstrip()
        if '=' not in line:continue
        k,v=line.split('=',1);os.environ.setdefault(k.strip(),v.strip().strip('"\''))

def maybe_unzip(path:Path)->tuple[Path,Path|None]:
    if path.is_dir():return path,None
    if path.suffix.lower()!='.zip':raise ValueError('dataset must be directory or zip')
    tmp=Path(tempfile.mkdtemp(prefix='cqe_eval_'));base=tmp.resolve()
    with zipfile.ZipFile(path) as arc:
        for m in arc.infolist():
            target=(tmp/m.filename).resolve()
            if base!=target and base not in target.parents:raise ValueError(f'Unsafe zip member {m.filename}')
        arc.extractall(tmp)
    children=[c for c in tmp.iterdir() if c.is_dir()];return (children[0] if len(children)==1 else tmp),tmp

def parse_args():
    p=argparse.ArgumentParser(description='CQE-17 strict binary LLM artifact evaluation')
    p.add_argument('--dataset',required=True,type=Path);p.add_argument('--extra-root',required=True,type=Path);p.add_argument('--output',required=True,type=Path)
    p.add_argument('--dataset-manifest',type=Path);p.add_argument('--questionnaire',type=Path);p.add_argument('--prompts',type=Path);p.add_argument('--metadata',type=Path);p.add_argument('--item-mapping',type=Path);p.add_argument('--env-file',type=Path);p.add_argument('--model');p.add_argument('--base-url');p.add_argument('--evidence-char-limit',type=int,default=FROZEN_COMMON_CHAR_LIMIT);p.add_argument('--system-label',default='ORCACLAW');p.add_argument('--expected-runs',type=int,default=5);p.add_argument('--run-ids',nargs='+');p.add_argument('--exclude-tasks',nargs='+');p.add_argument('--allow-incomplete-runs',action='store_true');p.add_argument('--dry-run',action='store_true');return p.parse_args()

def normalize_task_id(value:str)->str:
    token=value.strip().upper()
    if token.startswith('CQE'):token=token[3:]
    if not token.isdigit():raise ValueError(f'Invalid CQE task ID: {value}')
    task_id=f'CQE{int(token):02d}'
    if task_id not in TASK_IDS:raise ValueError(f'Unknown CQE task ID: {value}')
    return task_id

def normalize_run_id(value:str)->str:
    token=value.strip()
    if token.lower().startswith('run'):token=token[3:]
    if not token:raise ValueError(f'Invalid run ID: {value}')
    return token

def main()->int:
    args=parse_args();cfg=EvalConfig();pkg=Path(__file__).resolve().parents[1];load_env_file(args.env_file.resolve() if args.env_file else None)
    qpath=(args.questionnaire or pkg/cfg.questionnaire).resolve();ppath=(args.prompts or pkg/cfg.prompts).resolve();mpath=(args.metadata or pkg/cfg.metadata).resolve();item_mapping=(args.item_mapping or pkg/'metadata'/'CQE15_150_item_map.csv').resolve();extra=args.extra_root.resolve();output=args.output.resolve();model=args.model or os.environ.get('UQE_JUDGE_MODEL') or cfg.model;base=args.base_url or os.environ.get('LLM_BASE_URL') or os.environ.get('CHATANYWHERE_BASE_URL') or cfg.base_url;limit=args.evidence_char_limit
    rubrics=parse_questionnaire(qpath);prompts=parse_prompts(ppath);metadata=json.loads(mpath.read_text(encoding='utf-8'))
    if set(prompts)!=set(rubrics) or set(metadata)!=set(rubrics):raise ValueError('Prompt/rubric/metadata task mismatch')
    qdig=sha256_file(qpath);pdig=sha256_file(ppath);mdig=sha256_file(mpath);jdig=make_judge_config_digest(model,cfg.temperature,cfg.reasoning_effort,cfg.max_completion_tokens)
    root,tmp=maybe_unzip(args.dataset.resolve())
    try:
        runs=discover(root,args.dataset_manifest.resolve() if args.dataset_manifest else None)
        if args.run_ids:
            requested={normalize_run_id(value) for value in args.run_ids}
            available={str(run_id):run_id for run_id in runs}
            missing=sorted(requested-set(available))
            if missing:raise RuntimeError(f'Requested runs not found: {missing}; available={sorted(available)}')
            runs={available[run_id]:runs[available[run_id]] for run_id in sorted(requested)}
        excluded={normalize_task_id(value) for value in (args.exclude_tasks or [])}
        if excluded:
            runs={run_id:{task_id:path for task_id,path in mapping.items() if task_id not in excluded} for run_id,mapping in runs.items()}
        empty=[str(run_id) for run_id,mapping in runs.items() if not mapping]
        if empty:raise RuntimeError(f'No tasks remain after filtering for runs: {empty}')
        if not args.allow_incomplete_runs and len(runs)!=args.expected_runs:raise RuntimeError(f'Expected {args.expected_runs} physical runs, discovered {len(runs)}. Use --allow-incomplete-runs only for pilot/dry-run work.')
        included_tasks=sorted({task_id for mapping in runs.values() for task_id in mapping})
        jobs=[];versions=set();releases=set();eroot=output/'evidence'
        for rid,mapping in sorted(runs.items(),key=lambda kv:str(kv[0])):
            for tid,troot in sorted(mapping.items()):
                edir=extra/f'run{rid}'/tid;expected_items=[(item.item_id,item.question) for item in rubrics[tid].items];bundle=build_evidence(tid,troot,edir,rid,limit,expected_items,item_mapping);versions.add(bundle.extra_schema_version);releases.add(bundle.extra_release);write_bundle(eroot/f'run{rid}'/f'{tid}.md',bundle);jobs.append(JudgeJob(tid,str(rid),bundle,qdig,pdig,mdig,jdig,args.system_label))
        items_per_task=len(next(iter(rubrics.values())).items); manifest={'protocol':f'CQE 15-task protocol: {len(included_tasks)} tasks x {items_per_task} strict binary unweighted items','scoring_mode':f'unweighted_{items_per_task}_item_binary','score_domain':[0,1],'native_weights_applied':False,'evidence_mode':'with_extrac_cqe','system_label':args.system_label,'dataset':str(args.dataset.resolve()),'dataset_manifest':str(args.dataset_manifest.resolve()) if args.dataset_manifest else None,'extra_root':str(extra),'output':str(output),'runs':sorted(str(run_id) for run_id in runs),'physical_runs':len(runs),'expected_runs':args.expected_runs,'included_tasks':included_tasks,'excluded_tasks':sorted(excluded),'jobs':len(jobs),'items_per_task':items_per_task,'items':len(jobs)*items_per_task,'questionnaire':str(qpath),'questionnaire_digest':qdig,'prompts':str(ppath),'prompt_digest':pdig,'metadata':str(mpath),'metadata_digest':mdig,'evidence_char_limit':limit,'model':model,'base_url':base,'temperature':cfg.temperature,'reasoning_effort':cfg.reasoning_effort,'max_completion_tokens':cfg.max_completion_tokens,'judge_config_digest':jdig,'evaluator_version':cfg.evaluator_version,'extrac_cqe_versions':sorted(versions),'extrac_cqe_releases':sorted(releases)}
        output.mkdir(parents=True,exist_ok=True);(output/'run_config.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        if args.dry_run:print(json.dumps(manifest,ensure_ascii=False,indent=2));return 0
        key=os.environ.get('LLM_API_KEY') or os.environ.get('CHATANYWHERE_API_KEY') or os.environ.get('OPENAI_API_KEY')
        if not key:raise RuntimeError('Set LLM_API_KEY or pass --env-file')
        judge=Judge(key,base,model,cfg.temperature,cfg.reasoning_effort,cfg.max_concurrency,cfg.timeout_seconds,cfg.max_completion_tokens)
        responses=asyncio.run(score_all(jobs,rubrics,prompts,judge,output/'raw_judge_responses'));summary=write_all_reports(output,responses,rubrics,metadata);print(json.dumps(summary,ensure_ascii=False,indent=2));return 0
    finally:
        if tmp is not None:shutil.rmtree(tmp,ignore_errors=True)
if __name__=='__main__':raise SystemExit(main())
