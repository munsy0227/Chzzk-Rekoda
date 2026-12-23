# Continuity report Rust comparison

This is an isolated experiment. It reads the same NDJSON report format as
`continuity_report.py:summarize`, applies report-row and event checks represented
from `recording_continuity.py:parse_event`, and writes a summary JSON. It is not
wired into the recorder or project dependencies.

The Rust candidate uses `serde_json` and `chrono`; its timestamps accept the
RFC3339 subset. Python `datetime.fromisoformat` accepts additional spellings,
and Python integers are unbounded while this experiment stores `live_id` in
`i64`. Results are only claimed as equivalent for the recorded report and the
standard RFC3339 fixtures checked by `bench.py`.

`bench.py` compares the Python standard library `json` implementation with
Rust. It uses the same Python interpreter for the harness and the worker.
No extra Python packages are required.

Run these commands from the repository root on Linux with Python 3.12 and Cargo.
If you use a custom Cargo target directory, pass the executable path to
`bench.py` with `--rust-bin`.

```sh
cargo build --release --locked --manifest-path experiments/rust-profile/report/Cargo.toml
python3.12 experiments/rust-profile/report/bench.py --self-check
```

`--self-check` compares Rust summaries with the Python reference for generated
reports with 1,000, 10,000, and 100,000 checkpoints and a missing-footer report.
It covers valid, blank, malformed, duplicate, unresolved, and 20 ms threshold
rows. Both modes also include the original recorded report when present.
Otherwise, `--self-check` returns `null` for `existing_report` and the benchmark
measures only generated reports.

After choosing benchmark order and CPU availability, run:

```sh
python3.12 experiments/rust-profile/report/bench.py \
  --benchmark --rounds 5 --output experiments/rust-profile/report/benchmark-current.json
```

The raw output records five repetitions per candidate and dataset, worker wall
time, Linux `wait4` worker-tree CPU time, in-process algorithm wall time, and
candidate-local memory. `algorithm_cpu_ns` measures worker-only CPU time for
Python. The Rust binary does not report a separate algorithm CPU counter.
`startup_and_output_wall_ns_estimate` is the child wall time minus measured
input processing; it is an estimate, not a separate process-start measurement.
After processing, each worker samples its own `/proc/self/status`:
`process_self_vm_hwm_kib` is peak resident memory so far, and
`process_self_vm_rss_kib` is current resident memory, both in KiB. The raw
`wait4_child_ru_maxrss_kib_raw` is retained for diagnosis but excluded from
candidate comparisons because the parent can affect that high-water reading.
These process-local measurements do not include child processes such as FFmpeg.
