# SDX-Inspired Policy-Aware Network Traffic Controller

A Python-based research prototype exploring policy-driven traffic management and route-aware forwarding decisions inspired by Software-Defined Internet Exchange Points (SDX).

## Overview

This project investigates how user-defined forwarding policies can be represented, validated and translated into abstract forwarding rules within a simulated network environment.

The current implementation uses a configurable graph-based topology and demonstrates how forwarding decisions can change when network links become unavailable.

## Features

- JSON-based network topology configuration
- Configurable traffic forwarding policies
- Allow, block and redirect actions
- Breadth-first search-based path selection
- Reachability validation
- Interactive network link failure simulation
- Abstract match-action rule generation
- Basic exact-match policy conflict detection
- Automated unit testing
- Repeatable policy compilation benchmarking
- CSV-based experimental result recording
- Performance visualization using Matplotlib

## System Architecture

The prototype consists of four primary components:

1. **Topology configuration:** Defines the network and its connections.
2. **Policy interface:** Accepts user-defined forwarding policies.
3. **Policy compiler:** Validates policies and generates abstract forwarding rules.
4. **Experimental evaluation:** Measures policy compilation overhead across different policy counts.

## Technologies Used

- Python 3
- JSON
- Graph algorithms
- Breadth-First Search (BFS)
- Python unittest
- CSV
- Matplotlib

## Project Structure

```text
├── controller.py
├── topology.json
├── policies.json
├── test_controller.py
├── benchmark.py
├── benchmark_results.csv
├── visualize.py
├── performance_graph.png
├── conflict_demo.py
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/dhriti857-pcmnt/sdx-policy-aware-traffic-controller.git
```

Navigate to the project directory:

```bash
cd sdx-policy-aware-traffic-controller
```

Install the visualization dependency:

```bash
python3 -m pip install matplotlib
```

## Execution

Run the controller:

```bash
python3 controller.py
```

Run automated unit tests:

```bash
python3 -m unittest -v
```

Run the policy compilation benchmark:

```bash
python3 benchmark.py
```

Generate the performance graph:

```bash
python3 visualize.py
```

Demonstrate policy conflict detection:

```bash
python3 conflict_demo.py
```

## Experimental Evaluation

The benchmark evaluates policy compilation time for increasing numbers of policy entries:

- 10 policies
- 50 policies
- 100 policies
- 500 policies
- 1,000 policies

Each configuration is evaluated over 20 repetitions, and the average compilation time is recorded in a CSV file.

The current experiment uses repeated sample policies to evaluate compilation overhead rather than diverse real-world traffic policies.

## Limitations

This project is a logical network simulation and does not currently implement actual packet forwarding, BGP, OpenFlow or Mininet.

Conflict detection currently identifies simple conflicts between policies with identical traffic matches.

Benchmark results represent Python policy compilation overhead, not actual network throughput or packet latency.

## Future Development

- Mininet-based network emulation
- OpenFlow switch integration
- BGP route announcement processing
- Dynamic route-aware policy compilation
- Advanced policy conflict detection
- Scalability evaluation with larger network topologies
- Network responsiveness and recovery-time experiments

## Research Motivation

This prototype explores concepts relevant to software-defined networking, programmable forwarding and policy-aware Internet exchange architectures. It is intended as a foundation for further experimentation with SDX-inspired network systems.
