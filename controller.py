"""SDX-inspired policy and route simulator; no real packet forwarding."""
import json
from collections import deque
from time import perf_counter
from pathlib import Path

def shortest_path(graph, start, end, banned=None):
    if start not in graph or end not in graph:
        return None
    banned = banned or set()
    queue = deque([(start, [start])])
    seen = {start}
    while queue:
        node, path = queue.popleft()
        if node == end:
            return path
        for nxt in graph[node]:
            if frozenset((node, nxt)) not in banned and nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, path + [nxt]))
    return None

def compile_policy(policy, graph, banned=None):
    required = {'source', 'destination', 'protocol', 'action'}
    if not required <= policy.keys():
        raise ValueError('Missing required fields')
    src, dst = policy['source'], policy['destination']
    if src not in graph or dst not in graph:
        raise ValueError('Unknown endpoint')
    if policy['protocol'] not in ('TCP', 'UDP', 'HTTP'):
        raise ValueError('Unsupported protocol')
    action = policy['action']
    if action == 'block':
        return {'match': {k:policy[k] for k in ('source','destination','protocol')},
                'action':'drop', 'path':None}
    if action == 'allow':
        path = shortest_path(graph, src, dst, banned)
    elif action == 'redirect':
        via = policy.get('via')
        first = shortest_path(graph, src, via, banned)
        second = shortest_path(graph, via, dst, banned)
        path = first + second[1:] if first and second else None
    else:
        raise ValueError('Unsupported action')
    return {'match': {k:policy[k] for k in ('source','destination','protocol')},
            'action':'forward' if path else 'reject: no reachable path',
            'path':path}


def simulate_failure(graph, policies, node1, node2):
    if node1 not in graph or node2 not in graph:
        print("Invalid node")
        return

    if node2 not in graph[node1]:
        print("These nodes are not directly connected")
        return

    failed_links = {
        frozenset((node1, node2))
    }

    print("\nSimulating link failure:",
          node1, "-", node2)

    for policy in policies:
        result = compile_policy(
            policy, graph, failed_links
        )
        print(result)


def run():
    topology_file = Path(__file__).with_name("topology.json")

    with open(topology_file, "r") as file:
        graph = json.load(file)
    policies = json.loads(
        Path(__file__).with_name('policies.json').read_text()
    )

    for label, banned in [
        ('Baseline', set()),
        ('After simulated B-D link failure', {frozenset(('B', 'D'))})
    ]:
        start = perf_counter()
        rules = [compile_policy(p, graph, banned) for p in policies]
        elapsed = (perf_counter() - start) * 1000
        print(label)
        print(json.dumps(rules, indent=2))
        print(
            f'Compilation time: {elapsed:.3f} ms '
            '(single illustrative run, not a benchmark)'
        )

    print("\n--- Custom Network Simulation ---")

    node1 = input("Enter first node: ").strip().upper()
    node2 = input("Enter second node: ").strip().upper()

    simulate_failure(
        graph,
        policies,
        node1,
        node2
    )

def detect_conflicts(policies):
    conflicts = []

    for i in range(len(policies)):
        for j in range(i + 1, len(policies)):
            first = policies[i]
            second = policies[j]

            same_traffic = (
                first["source"] == second["source"]
                and first["destination"]
                == second["destination"]
                and first["protocol"]
                == second["protocol"]
            )

            different_action = (
                first["action"]
                != second["action"]
            )

            different_redirect = (
                first["action"] == "redirect"
                and second["action"] == "redirect"
                and first.get("via")
                != second.get("via")
            )

            if same_traffic and (
                different_action
                or different_redirect
            ):
                conflicts.append((i + 1, j + 1))

    return conflicts
if __name__ == '__main__':
    run()
