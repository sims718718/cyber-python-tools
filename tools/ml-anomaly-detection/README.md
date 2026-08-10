# ml-anomaly-detection

A small, self-contained anomaly-detection demo: synthetic "network traffic" data,
scored with scikit-learn's `IsolationForest`, summarized to stdout, and plotted
with matplotlib.

## What it does

`anomaly_detection.py` runs a complete, deterministic pipeline in one script:

1. **Generates** a synthetic network-flow dataset (160 rows) with a fixed NumPy
   seed — no bundled CSV, no external data, no network access. 150 rows look like
   ordinary traffic (modest packet sizes, low request rates, common ports like 80,
   443, 22); 10 rows are deliberately built to look like flood/scan/backdoor
   traffic (jumbo packets, very high request rates, ports like `31337`/`4444`,
   near-instant or unusually long sessions).
2. **Loads** the data into a pandas `DataFrame`.
3. **Flags anomalies** with `sklearn.ensemble.IsolationForest` (fixed
   `random_state`), using `packet_size_bytes`, `requests_per_sec`, `dst_port`,
   and `session_duration_sec` as features.
4. **Prints a summary** to stdout: total rows processed, number/percentage
   flagged, and a PrettyTable of the flagged rows sorted by anomaly score.
5. **Plots** `packet_size_bytes` vs. `requests_per_sec`, coloring normal points
   vs. flagged anomalies, and saves it to `anomaly_scatter.png` (headless —
   uses the `Agg` backend, no display required).

## Usage

```bash
python anomaly_detection.py
```

No arguments, no external data needed. Running it writes `anomaly_scatter.png`
into the current directory and prints the summary to stdout.

## Determinism

Every source of randomness is seeded (`numpy.random.default_rng(42)` for data
generation, `random_state=42` for `IsolationForest`), so re-running the script
produces byte-identical stdout and the same set of flagged rows every time —
there is no bundled data file to keep in sync, the data is regenerated from the
seed on every run.

Example output (from the seeded run in this repo):

```
Total rows processed: 160
Anomalies flagged:    10 (6.2%)
```

All 10 flagged rows are exactly the 10 deliberately-injected anomalous flows
(flow IDs 151–160) — the detector finds them with no false positives or false
negatives on this dataset.

## Dependencies

```bash
pip install pandas matplotlib scikit-learn prettytable
```

## Author

Raven Sims
