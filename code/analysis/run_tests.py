"""Run the retained evaluator unit tests with temporary output in one directory."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    output = args.output.resolve()
    if output.exists() or ROOT / "results" in output.parents:
        parser.error("Use a new output directory outside results/.")
    output.mkdir(parents=True)
    env = {**os.environ, "TEMP": str(output), "TMP": str(output), "TMPDIR": str(output),
           "CQE_JUDGE5_TEST_TMP": str(output / "cqe"), "PYTHONDONTWRITEBYTECODE": "1",
           "PYTHONIOENCODING": "utf-8"}
    # The retained evaluator tests are offline. Inherited proxy settings can
    # make HTTP clients request optional SOCKS support even though no request is
    # made, so keep the test environment independent of the host shell.
    for name in ("ALL_PROXY", "HTTP_PROXY", "HTTPS_PROXY", "all_proxy", "http_proxy", "https_proxy"):
        env.pop(name, None)
    (output / "cqe").mkdir()
    for suite, directory in [("cqe", "cqe/code"), ("sqt", "sqt"), ("process", "process")]:
        with (output / f"{suite}.log").open("w", encoding="utf-8") as log:
            result = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-v"],
                                    cwd=ROOT / "code" / "evaluators" / directory,
                                    env=env, stdout=log, stderr=subprocess.STDOUT)
        if result.returncode:
            raise SystemExit(f"FAILED: {suite}; see {output / (suite + '.log')}")
        print(f"PASS: {suite}")


if __name__ == "__main__":
    main()
