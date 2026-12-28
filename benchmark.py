import json
import csv
import time
from pathlib import Path

from controller import compile_policy


def load_topology():
    file_path = Path(__file__).with_name(
        "topology.json"
    )

    with open(file_path, "r") as file:
        return json.load(file)


def generate_policies(count):
    policies = []

    for i in range(count):
        policy = {
            "source": "A",
            "destination": "D",
            "protocol": "TCP",
            "action": "allow"
        }

        policies.append(policy)

    return policies


def measure_time(graph, policies):
    start = time.perf_counter()

    for policy in policies:
        compile_policy(policy, graph)

    end = time.perf_counter()

    return (end - start) * 1000


def run_benchmark():
    graph = load_topology()

    policy_counts = [10, 50, 100, 500, 1000]

    repetitions = 20

    results = []

    for count in policy_counts:
        policies = generate_policies(count)

        timings = []

        for i in range(repetitions):
            elapsed = measure_time(
                graph, policies
            )

            timings.append(elapsed)

        average = sum(timings) / repetitions

        results.append([count, average])

        print(
            f"Policies: {count}, "
            f"Average: {average:.4f} ms"
        )

    save_results(results)


def save_results(results):
    output_file = Path(__file__).with_name(
        "benchmark_results.csv"
    )

    with open(output_file, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Policy Count",
            "Average Compilation Time (ms)"
        ])

        writer.writerows(results)

    print("\nResults saved successfully!")


if __name__ == "__main__":
    run_benchmark()