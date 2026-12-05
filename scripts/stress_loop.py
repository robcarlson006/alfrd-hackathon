#!/usr/bin/env python3
"""Stress orchestrator: pull origin/main -> run full suite + seeded synthetic stress -> repeat.

    python3 scripts/stress_loop.py                 # loop until a failure (or Ctrl-C)
    python3 scripts/stress_loop.py --once --cases 200

Works in a detached worktree at .stress/wt so your own checkout is never touched. Each pass
uses a fresh seed, so even an unchanged main gets new synthetic data. The stress tests are
copied from this checkout, so you can extend them before they land on main.
Results: .stress/runs.jsonl; full pytest output of a failing pass: .stress/fail-<sha>-<seed>.log
"""
from __future__ import annotations

import argparse
import json
import os
import random
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / ".stress"
WT = STATE / "wt"
VENV = STATE / "venv"
PY = VENV / "bin" / "python"
STRESS_TEST = ROOT / "tests" / "test_stress_synthetic.py"
# pypdf 7 breaks sales-invoice text extraction (loaders.parse_sales_invoice), so stay on 6.x.
DEPS = ["fastapi", "uvicorn", "httpx", "pydantic", "pypdf>=6,<7", "openpyxl", "cryptography", "pytest"]


def sh(*cmd: str, cwd: Path = ROOT, **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, check=True, text=True, **kw)


def ensure_venv() -> None:
    if PY.exists():
        return
    if shutil.which("uv"):
        sh("uv", "venv", "-q", str(VENV))
        sh("uv", "pip", "install", "-q", "--python", str(PY), *DEPS)
    else:
        sh(sys.executable, "-m", "venv", str(VENV))
        sh(str(PY), "-m", "pip", "install", "-q", *DEPS)


def pull(branch: str) -> str:
    sh("git", "fetch", "-q", "origin", branch)
    if not WT.exists():
        sh("git", "worktree", "add", "-q", "--detach", str(WT), f"origin/{branch}")
    sh("git", "checkout", "-q", "--force", "--detach", f"origin/{branch}", cwd=WT)
    sh("git", "clean", "-qfdx", cwd=WT)  # drop last pass's copied test + caches
    shutil.copy2(STRESS_TEST, WT / "tests" / STRESS_TEST.name)
    return sh("git", "rev-parse", "--short", "HEAD", cwd=WT, capture_output=True).stdout.strip()


def run_pass(sha: str, seed: int, cases: int) -> bool:
    env = {**os.environ, "STRESS_SEED": str(seed), "STRESS_CASES": str(cases)}
    for k in ("ELEVENLABS_API_KEY", "ELEVENLABS_VOICE_ID", "N8N_WEBHOOK_URL"):
        env.pop(k, None)  # never hit real integrations from a stress loop
    start = time.monotonic()
    r = subprocess.run([str(PY), "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"],
                       cwd=WT, env=env, text=True, capture_output=True)
    ok = r.returncode == 0
    summary = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
    record = {"at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "commit": sha, "seed": seed,
              "cases": cases, "ok": ok, "seconds": round(time.monotonic() - start, 1), "summary": summary}
    with (STATE / "runs.jsonl").open("a") as f:
        f.write(json.dumps(record) + "\n")
    print(f"[{record['at']}] {sha} seed={seed} {'PASS' if ok else 'FAIL'} {summary} ({record['seconds']}s)", flush=True)
    if not ok:
        log = STATE / f"fail-{sha}-{seed}.log"
        log.write_text(r.stdout + r.stderr)
        print(f"  output: {log}\n  repro:  STRESS_SEED={seed} STRESS_CASES={cases} "
              f"python -m pytest tests/test_stress_synthetic.py", flush=True)
    return ok


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--branch", default="main")
    ap.add_argument("--cases", type=int, default=50, help="synthetic cases per test (default 50)")
    ap.add_argument("--interval", type=int, default=60, help="seconds to wait between passes (default 60)")
    ap.add_argument("--once", action="store_true", help="run a single pass and exit")
    args = ap.parse_args()

    STATE.mkdir(exist_ok=True)
    ensure_venv()
    while True:
        sha = pull(args.branch)
        if not run_pass(sha, random.randrange(1_000_000), args.cases):
            return 1  # stop so the failing commit + seed stay put for inspection
        if args.once:
            return 0
        time.sleep(args.interval)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
