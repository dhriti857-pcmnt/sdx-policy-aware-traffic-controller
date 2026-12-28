# SDX-Inspired Policy and Route Simulator

A small Python prototype exploring policy compilation and reachability-aware forwarding decisions inspired by software-defined Internet exchange points.

## Scope
This is a logical simulation using a graph and a simplified reachability model. It does not implement BGP, Mininet, OpenFlow, actual packet forwarding, or a full SDX. Nodes are abstract network endpoints, not autonomous systems.

## Features
- JSON-defined allow, block and redirect policies
- Input validation
- Breadth-first search for shortest paths
- Reachability checks and simulated link failures
- Compilation into abstract match/action rules
- Six unit tests

## Run
Requires Python 3; no external packages.
```bash
python controller.py
python -m unittest -v
```

## Design
`policies.json` contains user policies. `compile_policy` validates each policy and produces an abstract rule. `shortest_path` finds a path using BFS. A simulated failure removes a link from consideration. Block rules produce a drop action; allow and redirect rules require a reachable path.

## Example
In the topology A-B-D and A-C-D, traffic from A to D can use A-B-D initially. When B-D fails, the simulated path changes to A-C-D.

## Limitations and future work
The graph is manually configured and is not derived from BGP announcements. The redirect implementation finds two shortest path segments and does not guarantee a globally shortest simple path. Compilation time printed by the demo is illustrative only, not a rigorous benchmark. Future work: Mininet/OpenFlow integration, BGP route ingestion, conflict detection, and repeated performance experiments.
