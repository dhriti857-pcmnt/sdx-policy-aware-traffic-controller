# SDX-Inspired Policy-Aware Network Traffic Controller

A Python-based prototype exploring policy-driven network traffic management inspired by Software-Defined Internet Exchange Points (SDX).

## Features

- Configurable network topology using JSON
- Allow, block and redirect forwarding policies
- BFS-based path selection
- Reachability validation
- Interactive link failure simulation
- Basic policy conflict detection
- Automated unit testing
- Policy compilation benchmarking
- Performance visualization using Matplotlib

## Technologies

Python, JSON, Graph Algorithms, BFS, Matplotlib, CSV, unittest.

## Project Structure

- controller.py: Main controller
- topology.json: Network topology
- policies.json: Forwarding policies
- test_controller.py: Controller tests
- test_conflicts.py: Conflict detection tests
- benchmark.py: Benchmark experiments
- visualize.py: Performance graph generation
- conflict_demo.py: Conflict detection demonstration

## How to Run

Run the controller:

    python3 controller.py

Run the tests:

    python3 -m unittest -v

Run the benchmark:

    python3 benchmark.py

Generate the performance graph:

    python3 visualize.py

Run the conflict demonstration:

    python3 conflict_demo.py

## Experimental Evaluation

The benchmark measures average policy compilation time across 10, 50, 100, 500 and 1000 policy entries, with 20 repetitions per configuration.

![Policy Compilation Performance](performance_graph.png)

The experiment evaluates Python policy compilation overhead, not real packet latency or network throughput.

## Limitations

The current prototype uses a logical graph-based simulation. It does not yet implement Mininet, OpenFlow, BGP or actual packet forwarding. Conflict detection handles basic exact-match conflicts.

## Future Development

- Mininet integration
- OpenFlow-based forwarding
- BGP route processing
- Advanced policy conflict detection
- Network scalability experiments
