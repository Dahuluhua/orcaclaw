"""Prepare or run the isolated 375-job CQE Judge5 protocol.

Preparation is local-only.  Live mode resumes only strictly verified raw records,
issues missing jobs one at a time, and keeps all transient audit material external.
"""
from __future__ import annotations

import argparse, asyncio, csv, hashlib, json, os, shutil, sys, threading, time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parent
FROZEN = PROJECT / "CQE_CQEEI_vs_ORCACLAW_15x10_Judge5_MERGED_R18_20261011T161800"
DEFAULT_OUTPUT = PROJECT / "CQE_CQEEI_vs_ORCACLAW_15x10_Judge5_FULL_20261008"
TASKS = ("CQE01", "CQE02", "CQE03", "CQE04", "CQE05", "CQE06", "CQE07", "CQE08", "CQE09", "CQE10", "CQE11", "CQE12", "CQE13", "CQE14", "CQE15")
SYSTEMS = ("CQEEI", "ORCACLAW")
MODEL, BASE_URL, TEMPERATURE, REASONING, MAX_TOKENS, TIMEOUT = "deepseek-v4.1-flash", "https://api.openai-proxy.org/v1", 0.0, "provider_default", 40000, 1200.0
sys.path.insert(0, str(ROOT))
from cqe_eval.evidence import build_evidence, display_digest, render_display_view
from cqe_eval.judge5_reporting import write_judge5_reports
from cqe_eval.llm_judge import parse_json_content
from cqe_eval.pair_judge import PairJudge, PairJudgeJob, build_pair_request_payload, build_pair_user_prompt, make_pair_judge_config_digest, score_all_pairs, validate_pair_result
from cqe_eval.questionnaire import parse_prompts, parse_questionnaire

def now() -> str: return datetime.now(timezone.utc).isoformat()
def sha(path: Path) -> str: return hashlib.sha256(path.read_bytes()).hexdigest()
def dump(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True); tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"); tmp.replace(path)
def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as f: return list(csv.DictReader(f))
def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
def inside(path: Path, parent: Path) -> bool:
    p, q = path.resolve(), parent.resolve(); return p == q or q in p.parents
def overlap(a: Path, b: Path) -> bool: return inside(a,b) or inside(b,a)
def files(root: Path, suffix: str="*.json") -> int: return len(list(root.glob(suffix))) if root.is_dir() else 0

def code_guard() -> dict[str, str]:
    names=("scripts/run_full_judge5_background.py", "cqe_eval/pair_judge.py", "cqe_eval/evidence.py", "cqe_eval/questionnaire.py", "cqe_eval/judge5_reporting.py", "metadata/CQE15_450_declarative_catalog.json", "metadata/CQE15_150_item_map.csv", "CQE_Expert_Questionnaire_15x10_OC_EN.md", "prompts/CQE15_prompts.md", "metadata/CQE15_metadata.json")
    return {name: sha(ROOT/name) for name in names}

def formal_path(path: Path) -> Path:
    path=path.resolve()
    if path.parent != PROJECT.resolve() or path.exists(): raise ValueError("FULL output must be a fresh direct child of the Judge5 project")
    return path
def external_path(path: Path, output: Path, fresh: bool) -> Path:
    path=path.resolve()
    if fresh and path.exists(): raise FileExistsError(f"trace must be fresh: {path}")
    for protected in (PROJECT, FROZEN, output):
        if overlap(path, protected): raise ValueError("trace must be outside the project, frozen input, and formal output trees")
    return path

def stage(output: Path, trace: Path) -> None:
    if not FROZEN.is_dir(): raise FileNotFoundError(FROZEN)
    common=FROZEN/"common_extract"
    for system in SYSTEMS:
        for run in range(1,6):
            for task in TASKS:
                src=common/system/f"run{run}"/task
                if not (src/"evidence_index.md").is_file() or not (src/"extraction_meta.json").is_file(): raise RuntimeError(f"missing frozen source {src}")
    provenance=trace/"source_manifest_provenance"; provenance.mkdir(parents=True,exist_ok=True)
    for system in SYSTEMS:
        source_system=common/system; dest_system=output/"common_extract"/system
        for name in ("extraction_manifest.csv","extraction_manifest.json"):
            shutil.copy2(source_system/name, provenance/f"{system}_{name}")
        for run in range(1,6):
            for task in TASKS: shutil.copytree(source_system/f"run{run}"/task,dest_system/f"run{run}"/task)
        source_rows=read_csv(source_system/"extraction_manifest.csv")
        kept=[row for row in source_rows if row.get("task_id") in TASKS and str(row.get("run_id")) in {str(i) for i in range(1,6)}]
        if len(kept)!=75: raise RuntimeError(f"{system}: expected 75 retained common manifest rows")
        write_csv(dest_system/"extraction_manifest.csv",kept)
        manifest=json.loads((source_system/"extraction_manifest.json").read_text(encoding="utf-8"))
        manifest.update(included_tasks=list(TASKS),excluded_tasks=["QTB06","QTB07"],task_run_units=75,expected_task_run_units=75)
        dump(dest_system/"extraction_manifest.json",manifest)
    for name in ("pairing_manifest_75rows.csv", "cqeei_dataset_manifest_75rows.csv"):
        shutil.copy2(FROZEN/name, output/name)
    dump(output/"prepared_input_manifest.json", {"purpose":"isolated frozen common inputs for the CQE Judge5 full protocol", "llm_scoring_performed":False, "api_calls_made":0, "scientific_calculations_rerun":0, "copied_common_task_directories":150, "tasks":list(TASKS), "runs":5, "systems":list(SYSTEMS), "source_pairing_manifest_sha256":sha(FROZEN/"pairing_manifest_75rows.csv")})

def load_jobs(output: Path) -> tuple[list[PairJudgeJob], dict, dict, list[dict[str,str]], list[dict[str,str]]]:
    rubrics=parse_questionnaire(ROOT/"CQE_Expert_Questionnaire_15x10_OC_EN.md"); prompts=parse_prompts(ROOT/"prompts/CQE15_prompts.md")
    if set(rubrics)!=set(TASKS) or set(prompts)!=set(TASKS): raise RuntimeError("active questionnaire/prompt set mismatch")
    pair=output/"pairing_manifest_75rows.csv"; base=read_csv(pair); by={(r.get("task_id"),str(r.get("run_id"))):r for r in base}
    if len(base)!=75 or len(by)!=75 or set(by)!={(t,str(r)) for r in range(1,6) for t in TASKS}: raise RuntimeError("75-row pairing manifest mismatch")
    qdig,pdig,mdig,pairdig=sha(ROOT/"CQE_Expert_Questionnaire_15x10_OC_EN.md"),sha(ROOT/"prompts/CQE15_prompts.md"),sha(ROOT/"metadata/CQE15_metadata.json"),sha(pair)
    jdig=make_pair_judge_config_digest(MODEL,TEMPERATURE,REASONING,MAX_TOKENS); itemmap=ROOT/"metadata/CQE15_150_item_map.csv"; jobs=[]
    for run in map(str,range(1,6)):
      for task in TASKS:
        b=by[(task,run)]
        if b.get("pair_id")!=f"{task}__run{run}__judge1" or {b.get("candidate_A_system"),b.get("candidate_B_system")}!=set(SYSTEMS): raise RuntimeError(f"blocked pairing mismatch {task}/run{run}")
        expected=[(x.item_id,x.question) for x in rubrics[task].items]
        bundles={s:build_evidence(task, output/"common_extract"/s/f"run{run}"/task, output/"common_extract"/s/f"run{run}"/task, run, 40000, expected, itemmap) for s in SYSTEMS}
        for judge in range(1,6): jobs.append(PairJudgeJob(f"{task}__run{run}__judge{judge}",task,run,judge,b["candidate_A_system"],b["candidate_B_system"],bundles[b["candidate_A_system"]],bundles[b["candidate_B_system"]],qdig,pdig,mdig,jdig,pairdig))
    if len(jobs)!=375 or len({j.pair_id for j in jobs})!=375: raise RuntimeError("expected 375 unique jobs")
    rows=[]
    for j in jobs:
      rows.append({"pair_id":j.pair_id,"job_id":j.pair_id,"task_id":j.task_id,"run_id":j.run_id,"judge_id":str(j.judge_id),"base_pair_id":f"{j.task_id}__run{j.run_id}__judge1","candidate_A_system":j.candidate_a_system,"candidate_B_system":j.candidate_b_system,"candidate_A_digest":display_digest(j.candidate_a),"candidate_B_digest":display_digest(j.candidate_b),"candidate_A_source_bundle_digest":j.candidate_a.digest,"candidate_B_source_bundle_digest":j.candidate_b.digest,"candidate_A_extra_digest":j.candidate_a.extra_digest,"candidate_B_extra_digest":j.candidate_b.extra_digest,"questionnaire_digest":j.questionnaire_digest,"prompt_digest":j.prompt_digest,"metadata_digest":j.metadata_digest,"judge_config_digest":j.judge_config_digest,"pairing_manifest_digest":j.pairing_manifest_digest,"user_prompt_digest":hashlib.sha256(build_pair_user_prompt(j,rubrics[j.task_id],prompts[j.task_id]).encode()).hexdigest()})
    return jobs,rubrics,prompts,base,rows

def md_text(bundle) -> str:
    v=render_display_view(bundle); meta={"display_schema_version":v.display_schema_version,"display_transform":v.display_transform,"task_id":v.task_id,"run_id":v.run_id,"display_digest":v.display_digest,"source_bundle_digest":v.source_bundle_digest,"source_index_digest":v.source_index_digest}
    return f"---\n{json.dumps(meta,ensure_ascii=False)}\n---\n\n{v.text}"
def prepare(output: Path, trace: Path) -> dict:
    stage(output,trace); paired=output/"paired_eval"; jobs,rubrics,prompts,base,rows=load_jobs(output); evidence=[]
    seen=set()
    for j in jobs:
      for system,bundle in ((j.candidate_a_system,j.candidate_a),(j.candidate_b_system,j.candidate_b)):
        key=(system,j.run_id,j.task_id)
        if key in seen: continue
        seen.add(key); path=paired/"evidence"/system/f"run{j.run_id}"/f"{j.task_id}.md"; text=md_text(bundle); path.parent.mkdir(parents=True,exist_ok=True); path.write_text(text,encoding="utf-8")
        evidence.append({"path":str(path.relative_to(output)).replace("\\","/"),"sha256":sha(path),"display_digest":display_digest(bundle),"source_bundle_digest":bundle.digest,"source_index_digest":bundle.extra_digest})
    if len(evidence)!=150: raise RuntimeError("expected 150 display views")
    write_csv(paired/"audit"/"judge5_job_manifest_375rows.csv",rows); write_csv(paired/"audit"/"judge5_base_pair_manifest_75rows.csv",base); (paired/"raw_judge_responses").mkdir(parents=True)
    sem=hashlib.sha256(json.dumps(rows,sort_keys=True).encode()).hexdigest(); ev=hashlib.sha256(json.dumps(evidence,sort_keys=True).encode()).hexdigest()
    groups={}
    for r in rows: groups.setdefault((r["task_id"],r["run_id"]),[]).append(r)
    if any(len(g)!=5 or len({x["user_prompt_digest"] for x in g})!=1 for g in groups.values()): raise RuntimeError("replica prompt identity mismatch")
    config={"protocol":"CQE 15x10 paired Judge5 full 375 live evaluation","state":"PREPARED","prepared_only":True,"llm_scoring_performed":False,"api_calls_made":0,"systems":list(SYSTEMS),"included_tasks":list(TASKS),"physical_runs":5,"judge_replicas_per_task_run":5,"base_pairs":75,"jobs":375,"candidate_item_judgments_if_complete":7500,"items_per_task":10,"model":MODEL,"base_url":BASE_URL,"temperature":TEMPERATURE,"reasoning_effort":REASONING,"max_completion_tokens":MAX_TOKENS,"timeout_seconds":TIMEOUT,"max_concurrency":1,"raw_response_count":0,"semantic_job_digest":sem,"evidence_file_digest":ev,"source_code_sha256":code_guard(),"evidence_files":evidence,"job_manifest":"paired_eval/audit/judge5_job_manifest_375rows.csv","job_manifest_sha256":sha(paired/"audit"/"judge5_job_manifest_375rows.csv")}
    dump(paired/"run_config.json",config)
    plans=[]
    for j,r in zip(jobs,rows): plans.append({"pair_id":j.pair_id,"user_prompt_digest":r["user_prompt_digest"],"payload":build_pair_request_payload(MODEL,TEMPERATURE,MAX_TOKENS,REASONING,build_pair_user_prompt(j,rubrics[j.task_id],prompts[j.task_id]))})
    trace.mkdir(parents=True,exist_ok=True); dump(trace/"dry_plan_manifest.json",{"jobs":375,"views":150,"raw_response_count":0,"semantic_job_digest":sem,"evidence_file_digest":ev,"request_plan_digest":hashlib.sha256(json.dumps(plans,sort_keys=True).encode()).hexdigest(),"api_calls_made":0})
    for p in plans: dump(trace/"dry_plan"/"request_payloads"/f"{p['pair_id']}.json",p)
    return config

class Monitor:
 def __init__(self, trace:Path, output:Path): self.trace,self.output,self.lock=trace,output,threading.Lock(); self.status_path=trace.parent/"monitor_status.json"; self.data={"state":"PREPARING","pid":os.getpid(),"created_at":now(),"heartbeat_at":now(),"expected_jobs":375,"successful_records":0,"failed_attempts":0,"actual_attempts":0,"active_job":None,"exception":None}
 def update(self,**kw):
  with self.lock: self.data.update(kw); self.data.update(successful_records=files(self.output/"paired_eval"/"raw_judge_responses"),actual_attempts=files(self.trace/"actual"/"request_payloads"),failed_attempts=sum(json.loads(p.read_text(encoding="utf-8")).get("outcome")=="failed" for p in (self.trace/"actual"/"judge_attempts").glob("*.json")) if (self.trace/"actual"/"judge_attempts").is_dir() else 0,heartbeat_at=now()); dump(self.status_path,self.data)

def create_lock(path: Path, output: Path) -> None:
    record={"pid":os.getpid(),"created_at":now(),"command_fingerprint_sha256":hashlib.sha256("\0".join(sys.argv).encode()).hexdigest(),"output":str(output)}
    try:
        fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL)
    except FileExistsError as exc:
        raise RuntimeError("runner lock exists; a second worker must not replace monitor status") from exc
    with os.fdopen(fd,"w",encoding="utf-8") as handle: json.dump(record,handle,ensure_ascii=False,indent=2); handle.write("\n")

def strict_raw(jobs, rubrics, prompts, raw:Path) -> int:
    by={j.pair_id:j for j in jobs}; paths=list(raw.glob("*.json")) if raw.is_dir() else []
    for path in paths:
      row=json.loads(path.read_text(encoding="utf-8")); j=by.get(row.get("job_id"));
      if j is None or path.name!=f"{j.pair_id}.json": raise RuntimeError(f"unexpected raw file {path}")
      expected={"record_kind":"live_pair_judge5_response","job_id":j.pair_id,"pair_id":j.pair_id,"task_id":j.task_id,"run_id":j.run_id,"judge_id":j.judge_id,"user_prompt_digest":hashlib.sha256(build_pair_user_prompt(j,rubrics[j.task_id],prompts[j.task_id]).encode()).hexdigest(),"candidate_A_system":j.candidate_a_system,"candidate_B_system":j.candidate_b_system,"candidate_A_digest":display_digest(j.candidate_a),"candidate_B_digest":display_digest(j.candidate_b),"candidate_A_source_bundle_digest":j.candidate_a.digest,"candidate_B_source_bundle_digest":j.candidate_b.digest,"candidate_A_extra_digest":j.candidate_a.extra_digest,"candidate_B_extra_digest":j.candidate_b.extra_digest,"questionnaire_digest":j.questionnaire_digest,"prompt_digest":j.prompt_digest,"metadata_digest":j.metadata_digest,"judge_config_digest":j.judge_config_digest,"pairing_manifest_digest":j.pairing_manifest_digest}
      if any(row.get(k)!=v for k,v in expected.items()) or parse_json_content(row.get("raw_content", ""))!=row.get("result"): raise RuntimeError(f"raw cache mismatch {path}")
      validate_pair_result(row["result"],rubrics[j.task_id],j.task_id,j.run_id)
    return len(paths)

def run(output:Path, trace:Path, env:Path, repair_reason: str | None) -> None:
    paired=output/"paired_eval"; config=json.loads((paired/"run_config.json").read_text(encoding="utf-8")); jobs,rubrics,prompts,_base,rows=load_jobs(output)
    if hashlib.sha256(json.dumps(rows,sort_keys=True).encode()).hexdigest()!=config["semantic_job_digest"]: raise RuntimeError("semantic job guard mismatch")
    for e in config["evidence_files"]:
      if sha(output/e["path"])!=e["sha256"]: raise RuntimeError("prepared evidence file guard mismatch")
    raw=paired/"raw_judge_responses"; cached=strict_raw(jobs,rubrics,prompts,raw); current=code_guard()
    if current!=config["source_code_sha256"]:
      if not repair_reason: raise RuntimeError("source-code guard changed; rerun with an explicit --repair-reason only after reviewing the semantic guard")
      repair={"at":now(),"reason":repair_reason,"previous":config["source_code_sha256"],"current":current,"semantic_job_digest":config["semantic_job_digest"],"verified_cached_raw_count":cached}
      dump(trace/"repairs"/f"{int(time.time_ns())}_source_code_guard.json",repair)
      config["source_code_sha256"]=current; dump(paired/"run_config.json",config)
    for line in env.read_text(encoding="utf-8-sig").splitlines():
      if "=" in line and not line.lstrip().startswith("#"): k,v=line.removeprefix("export ").strip().split("=",1); os.environ[k.strip()]=v.strip().strip("\"'")
    key=next((os.environ.get(k) for k in ("LLM_API_KEY","CHATANYWHERE_API_KEY","OPENAI_API_KEY") if os.environ.get(k)),None)
    if not key: raise RuntimeError("no authorized API key in env file")
    mon=Monitor(trace,output); lock=trace/"runner.lock"
    create_lock(lock,output); mon.update(state="RUNNING",cached_records=cached)
    stop=threading.Event()
    def heartbeat() -> None:
      while not stop.wait(60): mon.update()
    threading.Thread(target=heartbeat,daemon=True).start()
    try:
      judge=PairJudge(key,BASE_URL,MODEL,TEMPERATURE,REASONING,1,TIMEOUT,MAX_TOKENS,trace/"actual"/"judge_attempts",trace/"actual"/"request_payloads",frozenset({401,402,403,404}))
      for j in jobs:
        mon.update(active_job=j.pair_id)
        asyncio.run(score_all_pairs([j],rubrics,prompts,judge,raw,failure_audit_dir=trace/"actual"/"judge_failures")); mon.update(last_completed_job=j.pair_id,active_job=None)
      responses=[json.loads((raw/f"{j.pair_id}.json").read_text(encoding="utf-8")) for j in jobs]; strict_raw(jobs,rubrics,prompts,raw); summary=write_judge5_reports(paired,responses,rubrics,rows)
      config.update(state="COMPLETE",prepared_only=False,llm_scoring_performed=True,raw_response_count=375,completed_jobs=375,api_calls_made=files(trace/"actual"/"request_payloads"),summary=summary); dump(paired/"run_config.json",config); mon.update(state="COMPLETE",active_job=None)
    except Exception as exc:
      config.update(state="NEEDS_ATTENTION",raw_response_count=files(raw)); dump(paired/"run_config.json",config); mon.update(state="NEEDS_ATTENTION",exception=judge.redact_text(f"{type(exc).__name__}: {exc}"),active_job=None); raise
    finally:
      stop.set(); lock.unlink(missing_ok=True)

def main() -> int:
 p=argparse.ArgumentParser(); g=p.add_mutually_exclusive_group(required=True); g.add_argument("--prepare",action="store_true"); g.add_argument("--run",action="store_true"); p.add_argument("--output",type=Path,default=DEFAULT_OUTPUT); p.add_argument("--trace-output",type=Path,required=True); p.add_argument("--env-file",type=Path); p.add_argument("--repair-reason"); a=p.parse_args(); output=a.output.resolve(); trace=a.trace_output.resolve()
 if a.prepare:
  config=prepare(formal_path(output),external_path(trace,output,True)); Monitor(trace,output).update(state="PREPARED",semantic_job_digest=config["semantic_job_digest"]); print(json.dumps({"status":"PREPARED","jobs":375,"views":150,"raw":0,"output":str(output),"trace":str(trace)},ensure_ascii=False)); return 0
 if not output.is_dir() or not trace.is_dir() or not a.env_file: raise RuntimeError("--run requires prepared output, trace, and explicit env file")
 try:
  run(output,trace,a.env_file.resolve(),a.repair_reason)
 except Exception as exc:
  lock=trace/"runner.lock"; status=trace.parent/"monitor_status.json"
  current=json.loads(status.read_text(encoding="utf-8")) if status.is_file() else {}
  if not lock.exists() and current.get("state") != "NEEDS_ATTENTION": Monitor(trace,output).update(state="NEEDS_ATTENTION",exception=f"preflight: {type(exc).__name__}: {exc}")
  raise
 return 0
if __name__=="__main__": raise SystemExit(main())
