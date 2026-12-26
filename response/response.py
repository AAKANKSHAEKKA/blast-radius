"""What to block."""
import networkx as nx

from graph.network import CRITICAL


def recommend(network, compromised):
    """Links that cut off critical devices with the least disruption."""
    graph = network.copy()
    clean = [n for n in graph if graph.in_degree(n) == 0 and n not in compromised]

    # A link used by more clean devices costs more to block
    for a, b in graph.edges:
        users = sum(1 for c in clean if nx.has_path(network, c, a))
        graph[a][b]["capacity"] = 1 + users

    for device in compromised:
        graph.add_edge("attacker", device)
    for target in CRITICAL:
        if target in graph and target not in compromised:
            graph.add_edge(target, "goal")
    if "attacker" not in graph or "goal" not in graph:
        return []

    _, (reachable, rest) = nx.minimum_cut(graph, "attacker", "goal")
    return [(a, b) for a, b in network.edges if a in reachable and b in rest]
