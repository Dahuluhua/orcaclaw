#!/usr/bin/env bash
set -euo pipefail

INPUT_FILE="${1:-ORCA.inp}"
OUTPUT_DIR="${2:-generated_outputs}"
REMOTE_ENV="${3:-remote_env.sh}"

mkdir -p "$OUTPUT_DIR"
STEM="$(basename "$INPUT_FILE" .inp)"
OUT_FILE="$OUTPUT_DIR/${STEM}.out"
ERR_FILE="$OUTPUT_DIR/${STEM}.err"
EXIT_FILE="$OUTPUT_DIR/${STEM}.exit_code"
LOG_FILE="job.log"

{
  echo "[run_orca_loop] started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "[run_orca_loop] input=$INPUT_FILE output_dir=$OUTPUT_DIR"
} >> "$LOG_FILE"

if [[ -f "$REMOTE_ENV" ]]; then
  # shellcheck source=/dev/null
  source "$REMOTE_ENV"
fi

touch "$OUTPUT_DIR/${STEM}.started"
touch "$OUTPUT_DIR/${STEM}.running"

ORCA_BIN="${ORCA_BIN:-orca}"
set +e
"$ORCA_BIN" "$INPUT_FILE" > "$OUT_FILE" 2> "$ERR_FILE"
CODE=$?
set -e

# ORCA can report startup/MPI errors in stdout/stderr while still returning a
# zero shell status. Treat a run as successful only when the normal ORCA
# termination marker is present in the main output.
if [[ "$CODE" == "0" ]]; then
  if grep -q "ORCA TERMINATED NORMALLY" "$OUT_FILE" 2>/dev/null; then
    CODE=0
  else
    CODE=10
    touch "$OUTPUT_DIR/${STEM}.orca_abnormal"
    {
      echo "[run_orca_loop] ORCA did not write a normal termination marker."
      if grep -qiE "error termination|aborting the run|not enough slots available|There are not enough slots" "$OUT_FILE" "$ERR_FILE" 2>/dev/null; then
        echo "[run_orca_loop] detected ORCA/OpenMPI error text in output."
      fi
    } >> "$LOG_FILE"
  fi
fi

rm -f "$OUTPUT_DIR/${STEM}.running"
echo "$CODE" > "$EXIT_FILE"
if [[ "$CODE" == "0" ]]; then
  touch "$OUTPUT_DIR/${STEM}.success"
else
  touch "$OUTPUT_DIR/${STEM}.failed"
fi

echo "[run_orca_loop] finished code=$CODE $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG_FILE"
exit 0
