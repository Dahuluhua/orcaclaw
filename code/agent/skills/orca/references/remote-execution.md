# Remote execution guidance

`submit_orca_remote_jobs` reserves work for a detached worker that owns upload, Slurm execution, download, cleanup, and parsing.

## Resources

- Begin with the probe's planning baseline and increase resources only when the method, system size, timing evidence, or an actual resource failure supports it.
- Normally pass `nprocs` and per-process `maxcore_mb`. `scheduler_cores` defaults to `nprocs`.
- `nprocs * maxcore_mb` is the aggregate ORCA memory budget. For single/array mode, `mem_mb` is total Slurm memory per job, not per process. Leave room for process overhead.
- The submit-time resource object is authoritative and rewrites staged `%pal`/`%maxcore`; input directives alone do not reserve scheduler resources.

## Producer files

Name each downstream file in the producer's `retain_output_files` before submission. After successful completion, pass the returned artifact as:

```json
{"relpath": ".../ORCA.gbw", "filename": "seed.gbw"}
```

The consumer input must also contain `MOREAD` and a matching `%moinp "seed.gbw"` for orbital reuse. Check the submission's `input_sidecar_usage` observation. Do not overwrite an artifact already referenced by an accepted submission; write a new path and submit the revision separately.

## Asynchronous boundary

An accepted background task will notify the same Session at terminal state. Do not poll or duplicate it in the same turn. On callback, inspect the referenced operation once and use job state, exit code, ORCA termination, parser record, and failure evidence. A downloaded failed output remains diagnostic evidence; it is not a successful calculation.

