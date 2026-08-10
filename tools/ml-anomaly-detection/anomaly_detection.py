"""
ML anomaly detection demo for synthetic network traffic.

Generates a small, deterministic synthetic dataset of network-flow-style
records (packet size, request rate, destination port, session duration),
flags outliers with scikit-learn's IsolationForest, prints a summary table
of the flagged rows to stdout, and saves a scatter plot (normal vs.
flagged) to a PNG file.

Everything is seeded (numpy's Generator and IsolationForest's
random_state), so two runs of this script produce byte-identical stdout
and an identical set of flagged rows.

Author: Raven Sims
"""

import numpy as np
import pandas as pd
from prettytable import PrettyTable
from sklearn.ensemble import IsolationForest

import matplotlib
matplotlib.use("Agg")  # headless — no display/GUI backend needed
import matplotlib.pyplot as plt

SEED = 42
N_NORMAL = 150
N_ANOMALOUS = 10
PLOT_PATH = "anomaly_scatter.png"


def generate_traffic(seed=SEED, n_normal=N_NORMAL, n_anomalous=N_ANOMALOUS):
    """Builds a synthetic "network traffic" DataFrame with a fixed seed.

    Most rows look like ordinary flows (modest packet sizes, low request
    rates, common ports, short-to-medium sessions). A handful of rows are
    deliberately built to look like flood/scan/backdoor traffic so the
    detector has a real signal to find.
    """
    rng = np.random.default_rng(seed)

    common_ports = [80, 443, 22, 53, 8080, 3389, 25, 110]

    normal = pd.DataFrame({
        "packet_size_bytes": rng.normal(500, 100, n_normal).clip(64, 1500).round().astype(int),
        "requests_per_sec": rng.normal(5, 2, n_normal).clip(0.1, None).round(2),
        "dst_port": rng.choice(common_ports, n_normal),
        "session_duration_sec": rng.normal(30, 10, n_normal).clip(1, None).round(1),
    })

    # Deliberately anomalous flows: jumbo/oversized packets, flood-level
    # request rates, ports associated with backdoors/scanners, and
    # sessions that are either near-instant or unusually long.
    backdoor_ports = [31337, 4444, 6667, 1337]
    anomalous = pd.DataFrame({
        "packet_size_bytes": rng.integers(6000, 9500, n_anomalous),
        "requests_per_sec": rng.uniform(150, 400, n_anomalous).round(2),
        "dst_port": rng.choice(backdoor_ports, n_anomalous),
        "session_duration_sec": rng.choice([0.2, 0.5, 500.0, 620.0], n_anomalous),
    })

    traffic = pd.concat([normal, anomalous], ignore_index=True)
    traffic.insert(0, "flow_id", range(1, len(traffic) + 1))

    # Shuffle so anomalies aren't all clustered at the end of the file.
    traffic = traffic.sample(frac=1, random_state=seed).reset_index(drop=True)
    return traffic


def detect_anomalies(traffic):
    """Fits IsolationForest and returns the DataFrame with two new columns:
    'anomaly_score' (higher = more normal) and 'is_anomaly' (bool).
    """
    features = ["packet_size_bytes", "requests_per_sec", "dst_port", "session_duration_sec"]
    contamination = N_ANOMALOUS / (N_NORMAL + N_ANOMALOUS)

    model = IsolationForest(
        n_estimators=100,
        contamination=contamination,
        random_state=SEED,
    )
    labels = model.fit_predict(traffic[features])           # -1 = anomaly, 1 = normal
    scores = model.decision_function(traffic[features])      # higher = more normal

    result = traffic.copy()
    result["anomaly_score"] = scores.round(4)
    result["is_anomaly"] = labels == -1
    return result


def print_summary(result):
    total = len(result)
    flagged = result[result["is_anomaly"]].sort_values("anomaly_score")
    pct = 100.0 * len(flagged) / total

    print("=== Network Traffic Anomaly Summary ===")
    print(f"Total rows processed: {total}")
    print(f"Anomalies flagged:    {len(flagged)} ({pct:.1f}%)")
    print()

    table = PrettyTable()
    table.field_names = [
        "flow_id", "packet_size_bytes", "requests_per_sec",
        "dst_port", "session_duration_sec", "anomaly_score",
    ]
    for _, row in flagged.iterrows():
        table.add_row([
            row.flow_id, row.packet_size_bytes, row.requests_per_sec,
            row.dst_port, row.session_duration_sec, row.anomaly_score,
        ])
    print("Flagged rows (most anomalous first):")
    print(table)


def plot_results(result, path=PLOT_PATH):
    normal = result[~result["is_anomaly"]]
    anomalies = result[result["is_anomaly"]]

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(
        normal["packet_size_bytes"], normal["requests_per_sec"],
        c="#4C72B0", label="normal", alpha=0.7, edgecolors="none",
    )
    ax.scatter(
        anomalies["packet_size_bytes"], anomalies["requests_per_sec"],
        c="#C44E52", label="anomaly", marker="x", s=80, linewidths=2,
    )
    ax.set_xlabel("packet_size_bytes")
    ax.set_ylabel("requests_per_sec")
    ax.set_title("IsolationForest: Synthetic Network Traffic Anomalies")
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=100)
    plt.close(fig)
    print(f"\nPlot saved to: {path}")


def main():
    traffic = generate_traffic()
    result = detect_anomalies(traffic)
    print_summary(result)
    plot_results(result)


if __name__ == "__main__":
    main()
