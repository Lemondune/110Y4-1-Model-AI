#!/usr/bin/env python3
"""Benchmark HOYA C runtime using bo2.txt via stdin."""
from __future__ import annotations

import re
import statistics
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "c_chat" / "chat_c384.exe"
MODEL = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "hoya_384.bin"
VOCAB = Path(sys.argv[3]) if len(sys.argv) > 3 else ROOT / "chatA4000" / "vocab.txt"
INPUT = Path(sys.argv[4]) if len(sys.argv) > 4 else ROOT / "bo2.txt"

payload = INPUT.read_bytes()
cmd = [str(EXE), str(MODEL), str(VOCAB)]


def run_once() -> tuple[float, int, int]:
    start = time.perf_counter()
    proc = subprocess.run(cmd, input=payload, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, cwd=ROOT, check=True)
    elapsed = time.perf_counter() - start
    output = proc.stdout.decode("utf-8", errors="replace")
    responses = re.findall(r"bot> ([^\r\n]*)", output)
    tokens = sum(len(re.findall(r'\w+|[^\w\s]', line)) for line in responses)
    return elapsed, tokens, len(responses)


# One complete startup/run is deliberately excluded from the measurements.
warm_elapsed, warm_tokens, warm_responses = run_once()
print(f"warmup: {warm_responses} responses, {warm_tokens} tokens (excluded)")

results = []
for i in range(1, 6):
    elapsed, tokens, responses = run_once()
    rate = tokens / elapsed if elapsed else 0.0
    results.append((elapsed, tokens, responses, rate))
    print(f"run {i}: {elapsed*1000:.3f} ms | {responses} responses | "
          f"{tokens} tokens | {rate:.3f} tokens/s")

median_rate = statistics.median(row[3] for row in results)
median_elapsed = statistics.median(row[0] for row in results)
print(f"median: {median_elapsed*1000:.3f} ms | "
      f"{statistics.median(row[1] for row in results):.0f} tokens | "
      f"{median_rate:.3f} tokens/s")

