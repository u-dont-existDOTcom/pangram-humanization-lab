#!/usr/bin/env python3
"""Dispatch explicitly approved, read-only writing-research packets in fresh Codex sessions."""
import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import time


PREFIX = """You are one bounded, fresh-context research worker. Only the task packet below is assigned. Do not inspect other lanes, past chats, prior evaluations, or hidden target/reference prose. Do not make detector submissions, other paid calls, repository mutations, or external account changes. Return your findings or one complete draft as requested; do not independently continue to another task. If information you need is missing, report it rather than seeking a hidden answer. These are transparent model-assisted development artifacts, not human-authored text.\n\nTASK PACKET:\n"""


def dump(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def prepare(paths):
    tasks, ids = [], set()
    for path in paths:
        packet = path.read_bytes()
        body = packet.decode("utf-8")
        if not body.strip():
            raise ValueError(f"Empty packet: {path}")
        lane = path.stem
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", lane) or lane in ids:
            raise ValueError(f"Packet names must have unique safe stems: {path}")
        ids.add(lane)
        tasks.append((lane, body, hashlib.sha256(packet).hexdigest()))
    return tasks


def run_task(task, output, timeout, executable):
    lane, body, packet_hash = task
    work = output / lane
    work.mkdir()
    final, events, stderr = work / "final.md", work / "events.jsonl", work / "stderr.log"
    argv = [executable, "exec", "--skip-git-repo-check", "--sandbox", "read-only",
            "--json", "-C", str(work), "-o", str(final), "-"]
    start = time.monotonic()
    status, code = "failed", None
    error = None
    try:
        with events.open("wb") as out, stderr.open("wb") as err:
            proc = subprocess.Popen(argv, cwd=work, stdin=subprocess.PIPE,
                                    stdout=out, stderr=err, start_new_session=True)
            try:
                proc.communicate((PREFIX + body).encode("utf-8"), timeout=timeout)
            except subprocess.TimeoutExpired:
                status = "timed_out"
                try:
                    os.killpg(proc.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    try:
                        os.killpg(proc.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                    proc.wait()
            code = proc.returncode
            if status != "timed_out" and code == 0 and final.is_file() and final.stat().st_size:
                status = "returned"
    except OSError as exc:
        error = str(exc)
    session = None
    if events.is_file():
        for line in events.open(encoding="utf-8", errors="replace"):
            try:
                event = json.loads(line)
            except (ValueError, TypeError):
                continue
            if isinstance(event, dict) and event.get("type") == "thread.started":
                session = event.get("thread_id")
                break
    receipt = {"lane": lane, "packet_sha256": packet_hash,
               "prompt_sha256": hashlib.sha256((PREFIX + body).encode("utf-8")).hexdigest(), "status": status,
               "exit_code": code, "session_id": session, "seconds": round(time.monotonic()-start, 2),
               "final_sha256": hashlib.sha256(final.read_bytes()).hexdigest() if final.is_file() else None,
               "error": error, "detector_authorization": False, "review": "pending integration"}
    dump(work / "receipt.json", receipt)
    return receipt


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packets", nargs="+", type=Path, help="One distinct, pre-frozen UTF-8 .md packet per fresh session")
    parser.add_argument("--out", required=True, type=Path, help="New output root (must not already exist in live mode)")
    parser.add_argument("--max-parallel", type=int, default=3, choices=(1, 2, 3))
    parser.add_argument("--timeout", type=int, default=900, help="Deadline for each started worker, in seconds")
    parser.add_argument("--run", action="store_true", help="Explicitly launch sessions using this account's model allowance")
    args = parser.parse_args(argv)
    if args.timeout < 1:
        parser.error("--timeout must be positive")
    try:
        tasks = prepare(args.packets)
    except (OSError, ValueError, UnicodeError) as exc:
        parser.error(str(exc))
    plan = {"max_parallel": args.max_parallel, "timeout_seconds": args.timeout,
            "mode": "live" if args.run else "dry-run", "no_automatic_retry": True,
            "tasks": [{"lane": lane, "packet_sha256": h} for lane, _, h in tasks]}
    if not args.run:
        print(json.dumps(plan, indent=2))
        return 0
    executable = shutil.which("codex")
    if not executable:
        parser.error("codex executable not found")
    output = args.out.resolve()
    try:
        output.mkdir(parents=True, exist_ok=False)
    except OSError as exc:
        parser.error(f"Cannot reserve a new output root (refuses repeated runs): {exc}")
    dump(output / "dispatch.json", plan)
    receipts = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.max_parallel) as pool:
        futures = {pool.submit(run_task, task, output, args.timeout, executable): task[0] for task in tasks}
        for future in concurrent.futures.as_completed(futures):
            try:
                receipt = future.result()
            except Exception as exc:
                receipt = {"lane": futures[future], "status": "failed", "error": str(exc)}
            receipts.append(receipt)
            print(json.dumps(receipt), flush=True)
            dump(output / "receipts.json", receipts)
    return 0 if all(r["status"] == "returned" for r in receipts) else 1


if __name__ == "__main__":
    sys.exit(main())
